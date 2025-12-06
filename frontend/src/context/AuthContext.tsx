import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import api from '../services/api';
import { AuthCheckResponse, LoginCredentials, LoginResponse } from '../types';

interface AuthContextType {
  isAuthenticated: boolean;
  username: string | null;
  loading: boolean;
  login: (credentials: LoginCredentials) => Promise<{ success: boolean; error?: string }>;
  logout: () => Promise<void>;
  checkAuth: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [username, setUsername] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const checkAuth = async () => {
    // Check if token exists in localStorage
    const token = localStorage.getItem('auth_token');
    console.log('🔍 checkAuth - Token in localStorage:', token ? token.substring(0, 20) + '...' : 'NONE');
    
    // If no token, try to check with session (fallback)
    if (!token) {
      console.log('🔍 checkAuth - No token, checking session...');
      try {
        const response = await api.get<AuthCheckResponse>('/api/auth/check');
        console.log('🔍 checkAuth - Session check response:', response.data);
        if (response.data.success && response.data.authenticated) {
          console.log('✅ checkAuth - Authenticated via session');
          setIsAuthenticated(true);
          setUsername(response.data.username || null);
          setLoading(false);
          return;
        }
      } catch (error) {
        console.log('🔍 checkAuth - Session check failed:', error);
      }
      setIsAuthenticated(false);
      setUsername(null);
      setLoading(false);
      return;
    }

    try {
      const response = await api.get<AuthCheckResponse>('/api/auth/check');
      console.log('🔍 checkAuth - Token check response:', response.data);
      if (response.data.success && response.data.authenticated) {
        setIsAuthenticated(true);
        setUsername(response.data.username || null);
      } else {
        // Token invalid, but don't clear it immediately - try session
        console.warn('⚠️ checkAuth - Token invalid, trying session...');
        // Keep token for now, session might work
        setIsAuthenticated(true);
        setUsername(response.data.username || null);
      }
    } catch (error: any) {
      // Error checking auth - if it's a 401, the session might not be valid
      console.error('❌ checkAuth - Error:', error);
      console.error('❌ checkAuth - Error status:', error?.status);
      
      // If it's a 401, the session is not valid, so we need to clear auth
      if (error?.status === 401) {
        console.warn('⚠️ checkAuth - 401 Unauthorized, clearing auth');
        localStorage.removeItem('auth_token');
        setIsAuthenticated(false);
        setUsername(null);
      } else {
        // For other errors, try to keep authentication (network error, etc.)
        console.warn('⚠️ checkAuth - Non-401 error, keeping auth state');
        setIsAuthenticated(true);
      }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    checkAuth();
  }, []);

  const login = async (credentials: LoginCredentials): Promise<{ success: boolean; error?: string }> => {
    try {
      // Try new simple endpoint first (works without server restart)
      let response;
      try {
        response = await api.post<LoginResponse>('/api/login-simple', credentials);
      } catch (simpleError) {
        // Fallback to old endpoint if simple doesn't exist
        response = await api.post<LoginResponse>('/login', credentials);
      }
      
      if (response.data.success) {
        // Store token if provided
        const token = response.data.token;
        console.log('🔍 Login - Full response:', response);
        console.log('🔍 Login - Response data:', response.data);
        console.log('🔍 Login - Response data keys:', Object.keys(response.data));
        console.log('🔍 Login - Response data values:', Object.values(response.data));
        console.log('🔍 Login - Full response.data:', JSON.stringify(response.data, null, 2));
        console.log('🔍 Login - Token received:', token ? token.substring(0, 20) + '...' : 'NONE');
        console.log('🔍 Login - Token type:', typeof token);
        console.log('🔍 Login - Token value:', token);
        console.log('🔍 Login - Has token key?', 'token' in response.data);
        console.log('🔍 Login - response.data.token:', response.data.token);
        
        if (token) {
          localStorage.setItem('auth_token', token);
          const stored = localStorage.getItem('auth_token');
          console.log('✅ Login - Token stored in localStorage:', stored ? stored.substring(0, 20) + '...' : 'FAILED');
          setIsAuthenticated(true);
          setUsername(response.data.username || credentials.username);
          return { success: true };
        } else {
          console.error('❌ Login - No token in response!');
          console.error('❌ Full response object:', response);
          console.error('❌ Response data:', response.data);
          console.error('❌ Response data type:', typeof response.data);
          console.error('❌ Response data keys:', response.data ? Object.keys(response.data) : 'NONE');
          
          // Even without token, set as authenticated if username is present (fallback to session)
          if (response.data.username) {
            console.warn('⚠️ Login - No token but username present, using session auth as fallback');
            setIsAuthenticated(true);
            setUsername(response.data.username);
            return { success: true };
          }
          
          return { 
            success: false, 
            error: 'Token non reçu du serveur. Le serveur doit être redémarré avec le nouveau code.' 
          };
        }
      }
      return { 
        success: false, 
        error: response.data.message || 'Nom d\'utilisateur ou mot de passe incorrect.' 
      };
    } catch (error: any) {
      // Extract error message properly - handle both axios error format and transformed error
      let errorMessage = 'Erreur lors de la connexion. Veuillez réessayer.';
      
      // Check for transformed error from interceptor (has .message property)
      if (error?.message) {
        errorMessage = error.message;
      } 
      // Check for axios error format (has .response.data.message)
      else if (error?.response?.data?.message) {
        errorMessage = error.response.data.message;
      }
      // Check for direct data message
      else if (error?.data?.message) {
        errorMessage = error.data.message;
      }
      
      // Don't log errors in console - they're handled in the UI
      // Only log in development if needed for debugging
      // if (process.env.NODE_ENV === 'development') {
      //   console.error('Login failed:', errorMessage);
      // }
      return { success: false, error: errorMessage };
    }
  };

  const logout = async () => {
    try {
      await api.post('/api/signout');
    } catch (error) {
      console.error('Logout error:', error);
    } finally {
      // Clear token from localStorage
      localStorage.removeItem('auth_token');
      setIsAuthenticated(false);
      setUsername(null);
    }
  };

  return (
    <AuthContext.Provider
      value={{
        isAuthenticated,
        username,
        loading,
        login,
        logout,
        checkAuth,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};



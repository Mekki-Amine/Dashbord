import axios, { AxiosError, InternalAxiosRequestConfig, AxiosResponse } from 'axios';

const api = axios.create({
    baseURL: process.env.REACT_APP_API_URL || 'http://127.0.0.1:5000',
    timeout: 10000, // 10 seconds timeout
    withCredentials: true, // Important for session cookies
    headers: {
        'Content-Type': 'application/json',
    },
});

// Request interceptor - Add auth token to requests
api.interceptors.request.use(
    (config: InternalAxiosRequestConfig) => {
        // Get token from localStorage and add to Authorization header
        const token = localStorage.getItem('auth_token');
        if (token) {
            config.headers.Authorization = `Bearer ${token}`;
            console.log('🔍 API Request - Token added to header:', token.substring(0, 20) + '...');
        } else {
            console.log('🔍 API Request - No token found in localStorage');
        }
        console.log('🔍 API Request - URL:', config.url);
        console.log('🔍 API Request - Headers:', config.headers);
        return config;
    },
    (error: AxiosError) => {
        return Promise.reject(error);
    }
);

// Response interceptor for error handling
api.interceptors.response.use(
    (response: AxiosResponse) => {
        return response;
    },
    (error: AxiosError) => {
        if (error.response) {
            // Server responded with error status
            const status = error.response.status;
            const data = error.response.data as any;
            
            if (status === 401) {
                // Unauthorized - clear token and redirect
                console.error('❌ API Error 401 - Unauthorized');
                console.error('❌ Request URL:', error.config?.url);
                console.error('❌ Request headers:', error.config?.headers);
                console.error('❌ Response data:', data);
                const token = localStorage.getItem('auth_token');
                console.error('❌ Token in localStorage:', token ? token.substring(0, 20) + '...' : 'NONE');
                localStorage.removeItem('auth_token');
                // Don't redirect automatically, let the app handle it
                // if (window.location.pathname !== '/') {
                //     window.location.href = '/';
                // }
            }
            
            // Return a more user-friendly error
            const errorMessage = data?.message || error.message || 'Une erreur est survenue';
            return Promise.reject({
                message: errorMessage,
                status,
                data: data,
            });
        } else if (error.request) {
            // Request made but no response received
            return Promise.reject({
                message: 'Impossible de se connecter au serveur. Vérifiez votre connexion.',
                status: 0,
            });
        } else {
            // Something else happened
            return Promise.reject({
                message: error.message || 'Une erreur inattendue est survenue',
                status: 0,
            });
        }
    }
);

export default api;

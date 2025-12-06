/**
 * Type definitions for the application
 */

export interface User {
  username: string;
}

export interface LoginCredentials {
  username: string;
  password: string;
}

export interface LoginResponse {
  success: boolean;
  message?: string;
  username?: string;
  token?: string;
}

export interface PredictionRequest {
  tva: number | string;
}

export interface PredictionResponse {
  success: boolean;
  prediction: number;
  input?: {
    tva: number;
  };
  message?: string;
}

export interface AuthCheckResponse {
  success: boolean;
  authenticated: boolean;
  username?: string;
  message?: string;
}

export interface ApiError {
  message: string;
  status?: number;
}



"""
Configuration module for the Flask application.
Handles environment variables and application settings.
"""
import os
from pathlib import Path

class Config:
    """Base configuration class."""
    
    # Base directory
    BASE_DIR = Path(__file__).resolve().parent
    
    # Security
    # Use a fixed secret key in development to prevent session invalidation on restart
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-fixed-for-session-persistence-12345'
    
    # CORS settings
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
    
    # Model path
    MODEL_PATH = BASE_DIR / 'my_model_final.pkl'
    
    # Session configuration
    is_production = os.environ.get('FLASK_ENV') == 'production'
    SESSION_COOKIE_HTTPONLY = True
    # For CORS cross-origin requests, we need SameSite=None
    # In production with HTTPS, use Secure=True
    # In development with HTTP, use Secure=False (some browsers allow this for localhost)
    SESSION_COOKIE_SECURE = is_production
    SESSION_COOKIE_SAMESITE = 'None' if not is_production else 'Lax'
    # Set cookie domain to None to allow cross-port cookies
    SESSION_COOKIE_DOMAIN = None
    
    # API settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload size

class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    ENV = 'development'

class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    ENV = 'production'
    # SECRET_KEY will be inherited from Config class
    # Validation should be done at runtime when ProductionConfig is actually used

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}



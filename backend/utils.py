"""
Utility functions for the backend application.
"""
import logging
import secrets
from functools import wraps
from flask import jsonify, session, request
from werkzeug.security import generate_password_hash

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def validate_prediction_input(data):
    """
    Validate prediction input data.
    
    Args:
        data: Dictionary containing the input data
        
    Returns:
        tuple: (is_valid, error_message, value)
    """
    if not data or not isinstance(data, dict):
        return False, "Invalid request format", None
    
    if 'tva' not in data:
        return False, "Missing 'tva' parameter", None
    
    try:
        tva_value = float(data['tva'])
        if tva_value < 0:
            return False, "TVA value cannot be negative", None
        if tva_value > 1000000:  # Reasonable upper limit
            return False, "TVA value exceeds maximum allowed", None
        return True, None, tva_value
    except (ValueError, TypeError):
        return False, "Invalid TVA value. Must be a number", None

def validate_login_input(data):
    """
    Validate login input data.
    
    Args:
        data: Dictionary containing login credentials
        
    Returns:
        tuple: (is_valid, error_message, username, password)
    """
    if not data or not isinstance(data, dict):
        return False, "Invalid request format", None, None
    
    if 'username' not in data or 'password' not in data:
        return False, "Missing username or password", None, None
    
    username = data.get('username', '').strip()
    password = data.get('password', '')
    
    if not username:
        return False, "Username cannot be empty", None, None
    
    if not password:
        return False, "Password cannot be empty", None, None
    
    return True, None, username, password

def hash_password(password):
    """Hash a password using Werkzeug's password hashing."""
    return generate_password_hash(password)

# In-memory token storage (use Redis or database in production)
_token_store = {}  # {token: username}

def get_token_store_size():
    """Get the number of tokens in the store (for debugging)."""
    return len(_token_store)

def generate_auth_token(username):
    """Generate a secure authentication token for a user."""
    token = secrets.token_urlsafe(32)
    _token_store[token] = username
    logger.info(f"Generated token for user: {username}")
    return token

def validate_token(token):
    """Validate an authentication token and return the username if valid."""
    if not token:
        print("⚠️ validate_token - No token provided")
        return None
    username = _token_store.get(token)
    print(f"🔍 validate_token - Token lookup: {token[:30]}... -> {username}")
    print(f"🔍 validate_token - Token store size: {len(_token_store)}")
    if len(_token_store) > 0:
        print(f"🔍 validate_token - Token store keys (first 3): {[k[:30] + '...' for k in list(_token_store.keys())[:3]]}")
    return username

def revoke_token(token):
    """Revoke an authentication token."""
    if token in _token_store:
        username = _token_store.pop(token)
        logger.info(f"Revoked token for user: {username}")
        return True
    return False

def is_authenticated():
    """Check if user is authenticated via token or session."""
    # First check for token in Authorization header
    auth_header = request.headers.get('Authorization', '')
    print(f"\n🔍🔍🔍 is_authenticated - Authorization header: {auth_header[:100] if auth_header else 'NONE'}")
    
    if auth_header.startswith('Bearer '):
        token = auth_header[7:]  # Remove 'Bearer ' prefix
        print(f"🔍🔍🔍 is_authenticated - Token extracted: {token[:30]}...")
        username = validate_token(token)
        print(f"🔍🔍🔍 is_authenticated - Token validation result: {username}")
        if username:
            print(f"✅✅✅ is_authenticated - Token valid, user: {username}")
            return True
        else:
            print(f"⚠️ is_authenticated - Token invalid or expired")
    else:
        print(f"🔍🔍🔍 is_authenticated - No Bearer token found in header")
    
    # Fallback to session for backward compatibility
    session_user = session.get('user')
    print(f"🔍🔍🔍 is_authenticated - Session user: {session_user}")
    result = 'user' in session
    if result:
        print(f"✅✅✅ is_authenticated - Session valid, user: {session_user}")
    else:
        print(f"❌❌❌ is_authenticated - No valid authentication found")
    print(f"🔍🔍🔍 is_authenticated - Final result: {result}\n")
    return result

def get_current_user():
    """Get the current authenticated user."""
    # First check for token in Authorization header
    auth_header = request.headers.get('Authorization', '')
    if auth_header.startswith('Bearer '):
        token = auth_header[7:]  # Remove 'Bearer ' prefix
        username = validate_token(token)
        if username:
            return username
    
    # Fallback to session
    return session.get('user')

def require_auth(f):
    """Decorator to require authentication for routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        print(f"\n{'='*80}")
        print(f"🔒 require_auth - Checking authentication for {f.__name__}")
        print(f"🔒 require_auth - Request method: {request.method}")
        print(f"🔒 require_auth - Request URL: {request.url}")
        authenticated = is_authenticated()
        print(f"🔒 require_auth - Authentication result: {authenticated}")
        if not authenticated:
            print(f"❌❌❌ require_auth - Authentication FAILED for {f.__name__}")
            print(f"{'='*80}\n")
            return jsonify({"success": False, "message": "Authentication required"}), 401
        print(f"✅✅✅ require_auth - Authentication SUCCESS for {f.__name__}")
        print(f"{'='*80}\n")
        return f(*args, **kwargs)
    return decorated_function

def create_error_response(message, status_code=400):
    """Create a standardized error response."""
    return jsonify({"success": False, "message": message}), status_code

def create_success_response(data=None, message=None):
    """Create a standardized success response."""
    response = {"success": True}
    if data:
        response.update(data)
    if message:
        response["message"] = message
    return jsonify(response)



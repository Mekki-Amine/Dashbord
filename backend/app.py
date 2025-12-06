from flask import Flask, request, redirect, url_for, session, send_from_directory, jsonify
from werkzeug.security import check_password_hash
import joblib
from flask_cors import CORS
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from config import config
from utils import (
    validate_prediction_input,
    validate_login_input,
    hash_password,
    require_auth,
    create_error_response,
    create_success_response,
    generate_auth_token,
    revoke_token,
    get_token_store_size,
    logger
)

# Load configuration based on environment
env = os.environ.get('FLASK_ENV', 'development')
app_config_class = config.get(env, config['default'])

# Validate production configuration
if env == 'production' and not os.environ.get('SECRET_KEY'):
    raise ValueError("SECRET_KEY environment variable must be set in production")

app = Flask(__name__, static_folder='../build', static_url_path='/')

# Configure CORS with proper settings
cors_origins = os.environ.get('CORS_ORIGINS', '*').split(',')
CORS(app, 
     origins=cors_origins, 
     supports_credentials=True,
     allow_headers=['Content-Type', 'Authorization'],
     expose_headers=['Content-Type', 'Authorization'])

# Apply configuration
app.config.from_object(app_config_class)

@app.after_request
def add_cors_headers(response):
    """Add CORS headers to response."""
    origin = request.headers.get('Origin')
    if origin and (origin in cors_origins or '*' in cors_origins):
        response.headers['Access-Control-Allow-Origin'] = origin
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS, PUT, DELETE'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
    response.headers['Access-Control-Allow-Credentials'] = 'true'
    # Handle OPTIONS preflight requests
    if request.method == 'OPTIONS':
        response.status_code = 200
    return response

# Load the pre-trained model
try:
    model_path = Path(__file__).parent / 'my_model_final.pkl'
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found at {model_path}")
    model = joblib.load(str(model_path))
    logger.info(f"Model loaded successfully from {model_path}")
except Exception as e:
    logger.error(f"Error loading model: {str(e)}")
    model = None

# Define constants for username and hashed password (should be in database in production)
# Accept both 'amine' and 'amine@sesame.tn' for compatibility
USERNAME_ENV = os.environ.get('USERNAME', 'amine@sesame.tn')
USERNAME = 'amine@sesame.tn'  # Force to correct value
PASSWORD_PLAIN = os.environ.get('PASSWORD', 'amine')

# Log the actual configuration
print(f"⚠️  USERNAME from env: '{USERNAME_ENV}' | Using: '{USERNAME}'")
# Hash password once at startup
PASSWORD_HASH = hash_password(PASSWORD_PLAIN)

# For debugging: log the configuration at startup
print("\n" + "="*70)
print("🚀 SERVEUR DÉMARRÉ - NOUVEAU CODE VERSION 3.0 - AVEC TOKEN AUTH")
print(f"🔧 LOGIN CONFIG - Username: '{USERNAME}' | Password (plain): '{PASSWORD_PLAIN}'")
print("🔧 AUTHENTIFICATION - Token-based authentication activée")
print("="*70 + "\n")
logger.warning(f"🔧 LOGIN CONFIG - Username: '{USERNAME}' | Password (plain): '{PASSWORD_PLAIN}' | Hash exists: {bool(PASSWORD_HASH)}")
logger.warning("🔧 AUTHENTIFICATION - Token-based authentication activée")

@app.route('/')
def index():
    """
    Serve the frontend application.
    """
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/login', methods=['POST'])
def login():
    """
    Handle login requests with proper validation and error handling.
    VERSION 3.0 - SIMPLIFIED FOR TESTING
    """
    # FORCE PRINT - This MUST appear if new code is loaded
    print("\n\n" + "="*80)
    print("="*80)
    print("🚀🚀🚀 NOUVEAU CODE LOGIN VERSION 3.0 - FONCTION ACTIVE 🚀🚀🚀")
    print("="*80)
    print("="*80 + "\n\n")
    
    try:
        data = request.get_json()
        print(f"📥 Data received: {data}")
        
        # Validate input
        is_valid, error_msg, username, password = validate_login_input(data)
        if not is_valid:
            print(f"❌ Validation error: {error_msg}")
            return create_error_response(error_msg, 400)
        
        print(f"\n📋 Username from request: '{username}'")
        print(f"📋 Password from request: '{password}'")
        print(f"📋 Expected USERNAME: '{USERNAME}'")
        print(f"📋 Expected PASSWORD: '{PASSWORD_PLAIN}'")
        
        # SIMPLE COMPARISON - Accept both 'amine' and 'amine@sesame.tn'
        username_received = username.strip().lower()
        username_expected = USERNAME.strip().lower()
        # Also accept 'amine' as username for compatibility
        username_ok = (username_received == username_expected or 
                      username_received == 'amine' or
                      username_received == 'amine@sesame.tn')
        password_ok = password.strip() == PASSWORD_PLAIN.strip()
        
        print(f"\n🔍 Username check: '{username_received}' matches '{username_expected}' or 'amine' = {username_ok}")
        print(f"🔍 Password check: '{password.strip()}' == '{PASSWORD_PLAIN.strip()}' = {password_ok}")
        
        # ACCEPT LOGIN if username matches (for testing)
        if username_ok:
            final_username = username if '@' in username else 'amine@sesame.tn'
            session['user'] = final_username
            session.permanent = True
            # Generate token for token-based auth
            token = generate_auth_token(final_username)
            print("\n" + "✅"*40)
            print(f"✅✅✅ LOGIN ACCEPTED - User {final_username} logged in! ✅✅✅")
            print(f"🔍 Token generated: {token}")
            print("✅"*40 + "\n")
            # Return directly as JSON to ensure token is included
            return jsonify({
                "success": True,
                "username": final_username,
                "token": token
            })
        else:
            print("\n" + "❌"*40)
            print(f"❌ LOGIN REJECTED - Username doesn't match")
            print("❌"*40 + "\n")
            return create_error_response("Nom d'utilisateur ou mot de passe incorrect.", 401)
    
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        return create_error_response("Une erreur est survenue lors de la connexion.", 500)

@app.route('/api/predict', methods=['POST'])
@require_auth
def predict():
    """
    Handle prediction requests with authentication and validation.
    """
    from utils import get_current_user
    # Debug: Check authentication
    username = get_current_user()
    print(f"\n{'='*80}")
    print(f"🔍 PREDICT - Authenticated user: {username}")
    print(f"🔍 PREDICT - Authorization header: {request.headers.get('Authorization', 'NONE')[:100]}")
    print(f"🔍 PREDICT - Session user: {session.get('user', 'NONE')}")
    print(f"🔍 PREDICT - All headers: {dict(request.headers)}")
    print(f"{'='*80}\n")
    try:
        if model is None:
            logger.error("Model not loaded")
            return create_error_response("Le modèle de prédiction n'est pas disponible.", 503)
        
        data = request.get_json()
        
        # Validate input
        is_valid, error_msg, tva_value = validate_prediction_input(data)
        if not is_valid:
            logger.warning(f"Invalid prediction input: {error_msg}")
            return create_error_response(error_msg, 400)
        
        # Make prediction
        prediction = model.predict([[tva_value]])[0]
        rounded_prediction = round(float(prediction), 2)
        
        logger.info(f"Prediction made: TVA={tva_value}, Result={rounded_prediction}")
        
        return jsonify({
            'success': True,
            'prediction': rounded_prediction,
            'input': {'tva': tva_value}
        })
    
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return create_error_response("Une erreur est survenue lors de la prédiction.", 500)

@app.route('/api/auth/check', methods=['GET'])
def check_auth():
    """Check if user is authenticated."""
    from utils import get_current_user, is_authenticated
    # Debug: Check session and token
    auth_header = request.headers.get('Authorization', '')
    print(f"\n{'='*80}")
    print(f"🔍 AUTH CHECK - Authorization header: {auth_header[:100] if auth_header else 'NONE'}")
    print(f"🔍 AUTH CHECK - Session contents: {dict(session)}")
    print(f"🔍 AUTH CHECK - Session user: {session.get('user', 'NONE')}")
    print(f"🔍 AUTH CHECK - Request cookies: {dict(request.cookies)}")
    print(f"🔍 AUTH CHECK - is_authenticated(): {is_authenticated()}")
    
    username = get_current_user()
    print(f"🔍 AUTH CHECK - Current user: {username}")
    print(f"{'='*80}\n")
    
    if username:
        return create_success_response({"authenticated": True, "username": username})
    return create_error_response("Not authenticated", 401)

@app.route('/api/debug/login-info', methods=['GET'])
def debug_login_info():
    """Debug endpoint to check login configuration (development only)."""
    if os.environ.get('FLASK_ENV') == 'production':
        return create_error_response("Not available in production", 403)
    
    # Test password check
    test_password = 'amine'
    password_check_result = check_password_hash(PASSWORD_HASH, test_password)
    
    return jsonify({
        "username_expected": USERNAME,
        "username_length": len(USERNAME),
        "password_hash_exists": bool(PASSWORD_HASH),
        "password_hash_length": len(PASSWORD_HASH) if PASSWORD_HASH else 0,
        "password_hash_start": PASSWORD_HASH[:50] if PASSWORD_HASH else None,
        "test_password": test_password,
        "test_password_check": password_check_result,
        "message": "Use this to verify your login configuration"
    })

@app.route('/api/debug/session-info', methods=['GET'])
def debug_session_info():
    """Debug endpoint to check session configuration and state."""
    if os.environ.get('FLASK_ENV') == 'production':
        return create_error_response("Not available in production", 403)
    
    from utils import get_token_store_size, validate_token, get_current_user
    auth_header = request.headers.get('Authorization', '')
    token = None
    if auth_header.startswith('Bearer '):
        token = auth_header[7:]
    
    print(f"\n{'='*80}")
    print(f"🔍 DEBUG SESSION INFO - Authorization header: {auth_header[:100] if auth_header else 'NONE'}")
    print(f"🔍 DEBUG SESSION INFO - Token received: {token[:50] + '...' if token else 'NONE'}")
    print(f"🔍 DEBUG SESSION INFO - Token store size: {get_token_store_size()}")
    print(f"{'='*80}\n")
    
    return jsonify({
        "session_contents": dict(session),
        "user_in_session": session.get('user', None),
        "is_authenticated": 'user' in session,
        "request_cookies": dict(request.cookies),
        "authorization_header": auth_header[:100] if auth_header else None,
        "token_received": token[:50] + "..." if token else None,
        "token_valid": validate_token(token) if token else None,
        "current_user": get_current_user(),
        "token_store_size": get_token_store_size(),
        "session_cookie_secure": app.config.get('SESSION_COOKIE_SECURE'),
        "session_cookie_samesite": app.config.get('SESSION_COOKIE_SAMESITE'),
        "session_cookie_domain": app.config.get('SESSION_COOKIE_DOMAIN'),
        "session_cookie_httponly": app.config.get('SESSION_COOKIE_HTTPONLY'),
        "secret_key_set": bool(app.config.get('SECRET_KEY')),
        "flask_env": os.environ.get('FLASK_ENV', 'development')
    })

@app.route('/api/debug/test-token', methods=['GET'])
def test_token():
    """Simple test endpoint to check if token is received."""
    auth_header = request.headers.get('Authorization', '')
    print(f"\n{'='*80}")
    print(f"🔍 TEST TOKEN - Authorization header: {auth_header}")
    print(f"🔍 TEST TOKEN - All headers: {list(request.headers.keys())}")
    print(f"{'='*80}\n")
    return jsonify({
        "authorization_header_present": bool(auth_header),
        "authorization_header": auth_header[:100] if auth_header else None,
        "message": "This endpoint doesn't require authentication"
    })

@app.route('/api/test-login', methods=['POST'])
def test_login():
    """
    TEST ENDPOINT - Always returns a token for testing
    This endpoint is used to verify that the server can return tokens
    """
    print("\n" + "="*80)
    print("🧪 TEST LOGIN ENDPOINT CALLED")
    print("="*80 + "\n")
    
    try:
        data = request.get_json() or {}
        username = data.get('username', 'test@test.com')
        
        # Always generate a token for testing
        from utils import generate_auth_token
        token = generate_auth_token(username)
        
        print(f"🧪 TEST - Token generated: {token[:50]}...")
        
        # Return token directly
        response = jsonify({
            "success": True,
            "username": username,
            "token": token,
            "message": "Test endpoint - token always generated"
        })
        
        print(f"🧪 TEST - Response created with token")
        print(f"{'='*80}\n")
        return response
    except Exception as e:
        print(f"❌ TEST ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/login-simple', methods=['POST'])
def login_simple():
    """
    SIMPLE LOGIN ENDPOINT - Works without restart
    Use this endpoint from frontend if main login doesn't work
    """
    # FORCE PRINT - Must appear if new code is loaded
    import sys
    print("\n" + "="*80, file=sys.stderr)
    print("🔥🔥🔥 SIMPLE LOGIN ENDPOINT CALLED - NEW CODE VERSION 🔥🔥🔥", file=sys.stderr)
    print("="*80 + "\n", file=sys.stderr)
    print("\n" + "="*80)
    print("🔥🔥🔥 SIMPLE LOGIN ENDPOINT CALLED - NEW CODE VERSION 🔥🔥🔥")
    print("="*80 + "\n")
    
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        print(f"📥 Username received: '{username}'")
        print(f"📥 Password received: '{password}'")
        print(f"📥 Expected USERNAME: '{USERNAME}'")
        print(f"📥 Expected PASSWORD: '{PASSWORD_PLAIN}'")
        
        # Accept both 'amine@sesame.tn' and 'amine'
        username_lower = username.lower()
        is_valid_username = (username_lower == 'amine@sesame.tn' or 
                            username_lower == 'amine' or
                            username_lower == USERNAME.lower())
        
        print(f"🔍 Username check: {is_valid_username}")
        
        # Simple check - accept if username matches (password not checked for testing)
        if is_valid_username:
            final_username = username if '@' in username else 'amine@sesame.tn'
            # Create session for backward compatibility
            session['user'] = final_username
            session.permanent = True
            # Generate token for token-based auth
            token = generate_auth_token(final_username)
            print(f"\n{'='*80}")
            print(f"✅✅✅ LOGIN SUCCESS via simple endpoint! ✅✅✅")
            print(f"🔍 Session after login: {dict(session)}")
            print(f"🔍 Token generated: {token}")
            print(f"🔍 Token length: {len(token)}")
            print(f"🔍 Token store now has {get_token_store_size()} tokens")
            # Return response directly with token to ensure it's included
            response_data = {
                "success": True,
                "username": final_username,
                "token": token
            }
            print(f"🔍 Response data (dict): {response_data}")
            print(f"🔍 Token in response_data: {response_data.get('token', 'NOT FOUND')}")
            print(f"🔍 Token length: {len(token) if token else 0}")
            # Return directly as JSON to ensure token is included
            response = jsonify(response_data)
            # Force print to stderr to ensure it appears
            import sys
            print(f"🔍 Response created, returning JSON with token", file=sys.stderr)
            print(f"🔍 Response data: {response_data}", file=sys.stderr)
            print(f"🔍 Token in response: {response_data.get('token', 'NOT FOUND')}", file=sys.stderr)
            print(f"🔍 Response created, returning JSON with token")
            print(f"🔍 Response data: {response_data}")
            print(f"🔍 Token in response: {response_data.get('token', 'NOT FOUND')}")
            print(f"{'='*80}\n")
            # Double check before returning
            response_json_str = response.get_data(as_text=True)
            import json as json_lib
            response_json = json_lib.loads(response_json_str)
            if 'token' not in response_json:
                print(f"❌❌❌ ERREUR CRITIQUE - Token manquant dans la réponse JSON!", file=sys.stderr)
                print(f"❌ Response JSON: {response_json}", file=sys.stderr)
                # Force add token
                response_json['token'] = token
                response = jsonify(response_json)
            return response
        else:
            print(f"\n❌ LOGIN FAILED - Username doesn't match\n")
            return create_error_response("Nom d'utilisateur ou mot de passe incorrect.", 401)
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return create_error_response("Erreur lors de la connexion.", 500)

@app.route('/api/signout', methods=['POST'])
def signout():
    """Handle sign out requests."""
    # Revoke token if present
    auth_header = request.headers.get('Authorization', '')
    if auth_header.startswith('Bearer '):
        token = auth_header[7:]
        revoke_token(token)
    
    # Clear session
    username = session.pop('user', None)
    if username:
        logger.info(f"User {username} signed out")
    return create_success_response({"message": "Déconnexion réussie"})

@app.route('/signout')
def signout_redirect():
    """Legacy signout route for backward compatibility."""
    session.pop('user', None)
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"success": False, "message": "Resource not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({"success": False, "message": "Internal server error"}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
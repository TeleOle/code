from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
import hashlib
import hmac
import time
from datetime import datetime

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

# Bot Token - Replace with your actual bot token from @BotFather
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8432220753:AAG9vPoDs-Nmih1dYErjNKve1jYKEcsG_uw')

def validate_telegram_data(data: dict) -> bool:
    """Validate Telegram WebApp data to ensure it's authentic."""
    hash_value = data.pop('hash', None)
    if not hash_value:
        return False
    
    # Sort and prepare data check string
    data_check_arr = []
    for key in sorted(data.keys()):
        if key != 'hash':
            data_check_arr.append(f"{key}={data[key]}")
    
    data_check_string = '\n'.join(data_check_arr)
    
    # Create secret key
    secret_key = hmac.new(
        b'WebAppData',
        BOT_TOKEN.encode(),
        hashlib.sha256
    ).digest()
    
    # Calculate hash
    calculated_hash = hmac.new(
        secret_key,
        data_check_string.encode(),
        hashlib.sha256
    ).hexdigest()
    
    return calculated_hash == hash_value

@app.route('/')
def index():
    """Serve the main HTML page."""
    return send_from_directory('static', 'index.html')

@app.route('/api/init', methods=['POST'])
def init():
    """Initialize the Mini App with user data."""
    try:
        data = request.json
        
        # Validate Telegram data (in production, always validate!)
        is_valid = validate_telegram_data(data.copy())
        
        if not is_valid:
            return jsonify({
                'success': False,
                'error': 'Invalid Telegram data'
            }), 403
        
        # Extract user information
        user_data = json.loads(data.get('user', '{}'))
        user_id = user_data.get('id')
        first_name = user_data.get('first_name', '')
        last_name = user_data.get('last_name', '')
        username = user_data.get('username', '')
        
        # Store or retrieve user data from database here
        # For now, we'll just return a welcome response
        
        return jsonify({
            'success': True,
            'user': {
                'id': user_id,
                'first_name': first_name,
                'last_name': last_name,
                'username': username
            },
            'message': f'Welcome, {first_name}!'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/action', methods=['POST'])
def handle_action():
    """Handle user actions from the Mini App."""
    try:
        data = request.json
        action = data.get('action')
        user_data = json.loads(data.get('user', '{}'))
        user_id = user_data.get('id')
        
        # Handle different actions
        if action == 'click_button':
            # Process button click
            return jsonify({
                'success': True,
                'message': 'Button clicked successfully!',
                'data': {'action': action, 'timestamp': datetime.now().isoformat()}
            })
        
        elif action == 'save_data':
            # Save user data
            payload = data.get('payload', {})
            # Save to database here
            return jsonify({
                'success': True,
                'message': 'Data saved successfully!',
                'data': payload
            })
        
        else:
            return jsonify({
                'success': False,
                'error': 'Unknown action'
            }), 400
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/user-data', methods=['GET', 'POST'])
def user_data():
    """Get or update user-specific data."""
    try:
        if request.method == 'GET':
            # Retrieve user data
            init_data = request.headers.get('X-Telegram-Init-Data', '')
            # Parse and get user ID, then fetch from database
            # For demo, return sample data
            return jsonify({
                'success': True,
                'data': {
                    'score': 100,
                    'level': 5,
                    'coins': 500
                }
            })
        
        elif request.method == 'POST':
            # Update user data
            data = request.json
            # Save to database here
            return jsonify({
                'success': True,
                'message': 'User data updated!'
            })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

"""
Authentication Server
Handles user registration, login, and session management
"""

from flask import Flask, request, jsonify, session
from flask_cors import CORS
import hashlib
import json
import os
from datetime import datetime
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)  # Generate secure secret key
CORS(app, supports_credentials=True)

# Path to user database
DB_PATH = os.path.join(os.path.dirname(__file__), 'users_database.json')

# ============================================
# Database Helper Functions
# ============================================

def load_users():
    """Load users from JSON database"""
    if os.path.exists(DB_PATH):
        try:
            with open(DB_PATH, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_users(users):
    """Save users to JSON database"""
    with open(DB_PATH, 'w') as f:
        json.dump(users, f, indent=2)

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed_password):
    """Verify password against hash"""
    return hash_password(password) == hashed_password

def generate_user_id():
    """Generate unique user ID"""
    return secrets.token_hex(16)

# ============================================
# Authentication Routes
# ============================================

@app.route('/api/auth/register', methods=['POST'])
def register():
    """
    Register a new user
    
    Expected JSON payload:
    {
        "username": "johndoe",
        "email": "john@example.com",
        "password": "securepassword123",
        "full_name": "John Doe"
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400
        
        username = data['username'].lower().strip()
        email = data['email'].lower().strip()
        password = data['password']
        full_name = data.get('full_name', username)
        
        # Validate username and email
        if len(username) < 3:
            return jsonify({
                'success': False,
                'error': 'Username must be at least 3 characters'
            }), 400
        
        if len(password) < 6:
            return jsonify({
                'success': False,
                'error': 'Password must be at least 6 characters'
            }), 400
        
        if '@' not in email:
            return jsonify({
                'success': False,
                'error': 'Invalid email address'
            }), 400
        
        # Load existing users
        users = load_users()
        
        # Check if username or email already exists
        for user_id, user_data in users.items():
            if user_data['username'] == username:
                return jsonify({
                    'success': False,
                    'error': 'Username already exists'
                }), 409
            
            if user_data['email'] == email:
                return jsonify({
                    'success': False,
                    'error': 'Email already registered'
                }), 409
        
        # Create new user
        user_id = generate_user_id()
        users[user_id] = {
            'user_id': user_id,
            'username': username,
            'email': email,
            'password': hash_password(password),
            'full_name': full_name,
            'created_at': datetime.now().isoformat(),
            'profile': {
                'interests': [],
                'skills': [],
                'education_level': '',
                'career_preferences': {}
            },
            'quiz_history': [],
            'recommendations_history': []
        }
        
        # Save to database
        save_users(users)
        
        # Create session
        session['user_id'] = user_id
        session['username'] = username
        
        return jsonify({
            'success': True,
            'message': 'Registration successful',
            'user': {
                'user_id': user_id,
                'username': username,
                'email': email,
                'full_name': full_name
            }
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """
    Login user
    
    Expected JSON payload:
    {
        "username": "johndoe",
        "password": "securepassword123"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'username' not in data or 'password' not in data:
            return jsonify({
                'success': False,
                'error': 'Username and password required'
            }), 400
        
        username = data['username'].lower().strip()
        password = data['password']
        
        # Load users
        users = load_users()
        
        # Find user by username or email
        user_found = None
        for user_id, user_data in users.items():
            if user_data['username'] == username or user_data['email'] == username:
                user_found = user_data
                break
        
        if not user_found:
            return jsonify({
                'success': False,
                'error': 'Invalid username or password'
            }), 401
        
        # Verify password
        if not verify_password(password, user_found['password']):
            return jsonify({
                'success': False,
                'error': 'Invalid username or password'
            }), 401
        
        # Create session
        session['user_id'] = user_found['user_id']
        session['username'] = user_found['username']
        session['login_time'] = datetime.now().isoformat()
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': {
                'user_id': user_found['user_id'],
                'username': user_found['username'],
                'email': user_found['email'],
                'full_name': user_found['full_name']
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/auth/logout', methods=['POST'])
def logout():
    """Logout user and clear session"""
    try:
        session.clear()
        return jsonify({
            'success': True,
            'message': 'Logout successful'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/auth/check', methods=['GET'])
def check_auth():
    """Check if user is authenticated"""
    try:
        if 'user_id' in session:
            users = load_users()
            user_id = session['user_id']
            
            if user_id in users:
                user_data = users[user_id]
                return jsonify({
                    'success': True,
                    'authenticated': True,
                    'user': {
                        'user_id': user_data['user_id'],
                        'username': user_data['username'],
                        'email': user_data['email'],
                        'full_name': user_data['full_name']
                    }
                })
        
        return jsonify({
            'success': True,
            'authenticated': False
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ============================================
# User Profile Routes
# ============================================

@app.route('/api/user/profile', methods=['GET'])
def get_profile():
    """Get user profile"""
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'error': 'Not authenticated'
            }), 401
        
        users = load_users()
        user_id = session['user_id']
        
        if user_id not in users:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        user_data = users[user_id]
        
        # Remove password from response
        profile = user_data.copy()
        profile.pop('password', None)
        
        return jsonify({
            'success': True,
            'profile': profile
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/user/profile', methods=['PUT'])
def update_profile():
    """
    Update user profile
    
    Expected JSON payload:
    {
        "full_name": "John Doe",
        "profile": {
            "interests": ["technology", "healthcare"],
            "skills": ["programming", "communication"],
            "education_level": "Bachelor's Degree"
        }
    }
    """
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'error': 'Not authenticated'
            }), 401
        
        data = request.get_json()
        users = load_users()
        user_id = session['user_id']
        
        if user_id not in users:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        # Update user data
        if 'full_name' in data:
            users[user_id]['full_name'] = data['full_name']
        
        if 'profile' in data:
            users[user_id]['profile'].update(data['profile'])
        
        # Save changes
        save_users(users)
        
        return jsonify({
            'success': True,
            'message': 'Profile updated successfully',
            'profile': users[user_id]
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/user/recommendations/save', methods=['POST'])
def save_recommendations():
    """Save user's career recommendations"""
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'error': 'Not authenticated'
            }), 401
        
        data = request.get_json()
        users = load_users()
        user_id = session['user_id']
        
        if user_id not in users:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        # Save recommendations to history
        recommendation_entry = {
            'timestamp': datetime.now().isoformat(),
            'recommendations': data.get('recommendations', []),
            'user_input': data.get('user_input', {})
        }
        
        users[user_id]['recommendations_history'].append(recommendation_entry)
        
        # Keep only last 10 entries
        if len(users[user_id]['recommendations_history']) > 10:
            users[user_id]['recommendations_history'] = users[user_id]['recommendations_history'][-10:]
        
        save_users(users)
        
        return jsonify({
            'success': True,
            'message': 'Recommendations saved'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/user/quiz/save', methods=['POST'])
def save_quiz_result():
    """Save quiz results"""
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'error': 'Not authenticated'
            }), 401
        
        data = request.get_json()
        users = load_users()
        user_id = session['user_id']
        
        if user_id not in users:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        # Save quiz result
        quiz_entry = {
            'timestamp': datetime.now().isoformat(),
            'quiz_type': data.get('quiz_type', 'general'),
            'score': data.get('score', 0),
            'answers': data.get('answers', {}),
            'results': data.get('results', {})
        }
        
        users[user_id]['quiz_history'].append(quiz_entry)
        
        # Keep only last 20 entries
        if len(users[user_id]['quiz_history']) > 20:
            users[user_id]['quiz_history'] = users[user_id]['quiz_history'][-20:]
        
        save_users(users)
        
        return jsonify({
            'success': True,
            'message': 'Quiz result saved'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ============================================
# Password Management
# ============================================

@app.route('/api/auth/change-password', methods=['POST'])
def change_password():
    """
    Change user password
    
    Expected JSON payload:
    {
        "current_password": "oldpassword",
        "new_password": "newpassword"
    }
    """
    try:
        if 'user_id' not in session:
            return jsonify({
                'success': False,
                'error': 'Not authenticated'
            }), 401
        
        data = request.get_json()
        
        if not data or 'current_password' not in data or 'new_password' not in data:
            return jsonify({
                'success': False,
                'error': 'Current password and new password required'
            }), 400
        
        if len(data['new_password']) < 6:
            return jsonify({
                'success': False,
                'error': 'New password must be at least 6 characters'
            }), 400
        
        users = load_users()
        user_id = session['user_id']
        
        if user_id not in users:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        # Verify current password
        if not verify_password(data['current_password'], users[user_id]['password']):
            return jsonify({
                'success': False,
                'error': 'Current password is incorrect'
            }), 401
        
        # Update password
        users[user_id]['password'] = hash_password(data['new_password'])
        save_users(users)
        
        return jsonify({
            'success': True,
            'message': 'Password changed successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ============================================
# Error Handlers
# ============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

# ============================================
# Main Application Entry Point
# ============================================

if __name__ == '__main__':
    print("=" * 50)
    print("Personal Career Navigator - Authentication Server")
    print("=" * 50)
    print("Starting Flask auth server...")
    print("Server running on: http://localhost:5001")
    print("=" * 50)
    
    # Ensure database file exists
    if not os.path.exists(DB_PATH):
        save_users({})
        print(f"Created new user database: {DB_PATH}")
    
    # Run the Flask app
    app.run(
        host='0.0.0.0',
        port=5001,
        debug=True
    )

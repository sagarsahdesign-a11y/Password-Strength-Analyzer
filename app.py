from flask import Flask, render_template, request, jsonify
from database import init_db, is_password_in_history, save_password_to_history
from analyzer import analyze_password
import secrets
import string

app = Flask(__name__)

# Initialize database on startup
with app.app_context():
    init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    if not data or 'password' not in data:
        return jsonify({'error': 'No password provided'}), 400
    
    password = data['password']
    
    # 1. Check strength
    analysis_result = analyze_password(password)
    
    # 2. Check history (only check, do not save here)
    in_history = False
    if password:
        in_history = is_password_in_history(password)
        if in_history:
            analysis_result['feedback'].append("Warning: This password has been used before (History match).")
            # If it's a known reused password, drop score significantly
            analysis_result['score'] = min(analysis_result['score'], 20)
            analysis_result['category'] = 'Weak'
            
    analysis_result['in_history'] = in_history

    return jsonify(analysis_result)

@app.route('/api/save', methods=['POST'])
def save():
    data = request.get_json()
    if not data or 'password' not in data:
        return jsonify({'error': 'No password provided'}), 400
    
    password = data['password']
    if not password:
        return jsonify({'error': 'Empty password'}), 400
        
    if is_password_in_history(password):
        return jsonify({'success': False, 'message': 'Password reuse detected. Please choose a new password.'})
        
    save_password_to_history(password)
    return jsonify({'success': True, 'message': 'Password securely saved.'})

@app.route('/api/generate', methods=['GET'])
def generate_password():
    length = 16
    characters = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
    # Ensure at least one of each type
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice("!@#$%^&*()_+-=[]{}|;:,.<>?")
    ]
    # Fill the rest
    password += [secrets.choice(characters) for _ in range(length - 4)]
    
    # Shuffle
    secrets.SystemRandom().shuffle(password)
    password_str = ''.join(password)
    
    return jsonify({'password': password_str})

if __name__ == '__main__':
    app.run(debug=True)

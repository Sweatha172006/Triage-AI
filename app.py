"""
Smart Triage AI - Flask Web Application
Login-based, rule-driven medical triage system
""" 

from flask import Flask, render_template, request, session, redirect, url_for, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
import sqlite3
from datetime import datetime
from rules import TriageEngine

app = Flask(__name__)
app.secret_key = 'smart-triage-ai-secret-key-2026'

# Database setup
DATABASE = os.path.join(os.path.dirname(__file__), 'triage_users.db')

def get_db_connection():
    """Create database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with users table"""
    if not os.path.exists(DATABASE):
        conn = get_db_connection()
        conn.execute("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page - redirect to login if not authenticated"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        
        # Validation
        if not email or not password:
            error = "Email and password are required"
            return render_template('register.html', error=error)
        
        if password != confirm_password:
            error = "Passwords do not match"
            return render_template('register.html', error=error)
        
        if len(password) < 6:
            error = "Password must be at least 6 characters"
            return render_template('register.html', error=error)
        
        # Check if email already exists
        conn = get_db_connection()
        existing_user = conn.execute('SELECT id FROM users WHERE email = ?', (email,)).fetchone()
        
        if existing_user:
            conn.close()
            error = "Email already registered"
            return render_template('register.html', error=error)
        
        # Create new user
        try:
            hashed_password = generate_password_hash(password)
            conn.execute(
                'INSERT INTO users (email, password) VALUES (?, ?)',
                (email, hashed_password)
            )
            conn.commit()
            conn.close()
            
            success = "Registration successful! Please login."
            return render_template('login.html', success=success)
        except Exception as e:
            conn.close()
            error = f"Registration error: {str(e)}"
            return render_template('register.html', error=error)
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        
        if not email or not password:
            error = "Email and password are required"
            return render_template('login.html', error=error)
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['email'] = user['email']
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid email or password"
            return render_template('login.html', error=error)
    
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    return render_template('dashboard.html', email=session.get('email'))

@app.route('/triage', methods=['GET', 'POST'])
@login_required
def triage():
    """Main triage form page"""
    if request.method == 'POST':
        # Collect form data
        try:
            age = int(request.form.get('age', 0))
            fever = request.form.get('fever') == 'on'
            cough = request.form.get('cough') == 'on'
            fatigue = request.form.get('fatigue') == 'on'
            difficulty_breathing = request.form.get('difficulty_breathing') == 'on'
            chest_pain = request.form.get('chest_pain') == 'on'
            blood_pressure = request.form.get('blood_pressure', 'Normal')
            
            # Prepare data for triage engine
            symptoms = {
                'age': age,
                'fever': fever,
                'cough': cough,
                'fatigue': fatigue,
                'difficulty_breathing': difficulty_breathing,
                'chest_pain': chest_pain,
                'blood_pressure': blood_pressure
            }
            
            # Validate inputs
            engine = TriageEngine()
            is_valid, error_msg = engine.validate_inputs(symptoms)
            
            if not is_valid:
                return render_template('triage.html', error=error_msg)
            
            # Run triage assessment
            result = engine.assess_triage(symptoms)
            
            # Store result in session for display
            session['triage_result'] = {
                'urgency': result['urgency'],
                'explanations': result['explanations'],
                'recommended_action': result['recommended_action'],
                'risk_factors': result['risk_factors'],
                'timestamp': datetime.now().isoformat()
            }
            
            return redirect(url_for('result'))
        
        except Exception as e:
            error = f"Error processing form: {str(e)}"
            return render_template('triage.html', error=error)
    
    return render_template('triage.html')

@app.route('/result')
@login_required
def result():
    """Display triage result"""
    if 'triage_result' not in session:
        return redirect(url_for('triage'))
    
    result = session.get('triage_result')
    return render_template('result.html', result=result)

@app.route('/new-triage')
@login_required
def new_triage():
    """Start a new triage assessment"""
    session.pop('triage_result', None)
    return redirect(url_for('triage'))

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/api/check-urgency', methods=['POST'])
@login_required
def api_check_urgency():
    """API endpoint for real-time urgency check (AJAX)"""
    try:
        data = request.get_json()
        
        engine = TriageEngine()
        result = engine.assess_triage(data)
        
        return jsonify({
            'success': True,
            'urgency': result['urgency'],
            'explanations': result['explanations'],
            'recommended_action': result['recommended_action'],
            'risk_factors': result['risk_factors']
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('index.html'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('index.html'), 500

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)

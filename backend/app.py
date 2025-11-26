from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from auth import auth_bp
from attendance import att_bp
from employees import emp_bp
from database import init_db
from extensions import bcrypt
import os

# Initialize DB tables
init_db()

app = Flask(
    __name__,
    static_folder=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend')),
    static_url_path=''
)
app.config['JWT_SECRET_KEY'] = 'super-secret-key'

CORS(app)
jwt = JWTManager(app)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api')
app.register_blueprint(emp_bp, url_prefix='/api')
app.register_blueprint(att_bp, url_prefix='/api')

# Serve frontend pages
@app.route('/login')
def login_page():
    return send_from_directory(app.static_folder, 'login.html')

@app.route('/signup')
def signup_page():
    return send_from_directory(app.static_folder, 'signup.html')

@app.route('/dashboard')
def dashboard_page():
    return send_from_directory(app.static_folder, 'dashboard.html')

@app.route('/attendance-page')
def attendance_page():
    return send_from_directory(app.static_folder, 'attendance.html')

@app.route('/index')
def index_page():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/employees')
def employees_page():
    return send_from_directory(app.static_folder, 'employees.html')

if __name__ == '__main__':
    app.run(debug=True)

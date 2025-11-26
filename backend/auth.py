from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token
from extensions import bcrypt
from database import get_connection

# Blueprint initialization
auth_bp = Blueprint('auth', __name__, url_prefix='/api')

#from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token
from extensions import bcrypt
from database import get_connection

auth_bp = Blueprint('auth', __name__)

# ---------------- SIGNUP ----------------
@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not name or not email or not password:
        return jsonify({"msg": "Name, email, and password are required"}), 400

    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    if cursor.fetchone():
        cursor.close()
        conn.close()
        return jsonify({"msg": "Email already exists"}), 400

    cursor.execute(
        "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
        (name, email, hashed_pw)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "User created successfully"}), 201

# ---------------- LOGIN ----------------
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"msg": "Email and password are required"}), 400

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT u.id AS user_id, u.password, e.id AS employee_id
        FROM users u
        LEFT JOIN employees e ON e.user_id = u.id
        WHERE u.email = %s
    """, (email,))
    user = cursor.fetchone()

    if not user:
        cursor.close()
        conn.close()
        return jsonify({"msg": "User not found"}), 404

    if not bcrypt.check_password_hash(user['password'], password):
        cursor.close()
        conn.close()
        return jsonify({"msg": "Incorrect password"}), 401

    # Create employee if not exists
    if user['employee_id'] is None:
        cursor.execute("""
            INSERT INTO employees (user_id, name, email)
            VALUES (%s, %s, %s)
        """, (user['user_id'], email.split('@')[0], email))
        conn.commit()
        user['employee_id'] = cursor.lastrowid

    cursor.close()
    conn.close()

    access_token = create_access_token(identity=str(user['user_id']))
    refresh_token = create_refresh_token(identity=str(user['user_id']))

    # Send role info to frontend for redirect
    role = 'admin' if email == 'admin@example.com' else 'user'

    return jsonify({
        "token": access_token,
        "refresh_token": refresh_token,
        "employee_id": user['employee_id'],
        "role": role
    }), 200

# ---------------- EMPLOYEE CRUD ----------------
@auth_bp.route('/admin/employees', methods=['GET'])
def list_employees():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employees")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(result)

@auth_bp.route('/admin/employees', methods=['POST'])
def add_employee():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO employees (name,email,phone,position)
        VALUES (%s,%s,%s,%s)
    """, (data["name"], data["email"], data["phone"], data["position"]))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"msg": "Employee added"})

@auth_bp.route('/admin/employees/<int:id>', methods=['PUT'])
def update_emp(id):
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE employees SET name=%s,email=%s,phone=%s,position=%s WHERE id=%s
    """, (data["name"], data["email"], data["phone"], data["position"], id))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"msg": "Employee updated"})

@auth_bp.route('/admin/employees/<int:id>', methods=['DELETE'])
def delete_emp(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"msg": "Employee deleted"})

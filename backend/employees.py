from flask import Blueprint, request, jsonify
from database import get_connection

emp_bp = Blueprint('emp_bp', __name__)

@emp_bp.route('/employee-by-email', methods=['POST'])
def employee_by_email():
    data = request.get_json()
    if not data or "email" not in data:
        return jsonify({"error": "Email is required"}), 400

    email = data["email"]

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM employees WHERE email=%s", (email,))
        employee = cursor.fetchone()
        if not employee:
            return jsonify({"msg": "Employee not found"}), 404
        return jsonify(employee), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

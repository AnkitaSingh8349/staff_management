# File: backend/attendance.py
from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import get_connection
from datetime import datetime

att_bp = Blueprint('attendance', __name__)

# Helper to get employee_id from user_id
def get_employee_id(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id FROM employees WHERE user_id=%s", (user_id,))
        row = cursor.fetchone()
        return row[0] if row else None
    finally:
        cursor.close()
        conn.close()

# -------------------------
# CHECK-IN
# -------------------------
@att_bp.route('/attendance/checkin', methods=['POST'])
@jwt_required()
def check_in():
    user_id = get_jwt_identity()
    emp_id = get_employee_id(user_id)
    if not emp_id:
        return jsonify({"error": "Employee not found"}), 404

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT id FROM attendance WHERE employee_id=%s AND check_out IS NULL",
            (emp_id,)
        )
        if cursor.fetchone():
            return jsonify({"msg": "Already checked in"}), 400

        cursor.execute(
            "INSERT INTO attendance (employee_id, check_in) VALUES (%s, %s)",
            (emp_id, datetime.utcnow())
        )
        conn.commit()
        return jsonify({"msg": "Checked in successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# -------------------------
# CHECK-OUT
# -------------------------
@att_bp.route('/attendance/checkout/<int:att_id>', methods=['PUT'])
@jwt_required()
def check_out(att_id):
    user_id = get_jwt_identity()
    emp_id = get_employee_id(user_id)
    if not emp_id:
        return jsonify({"error": "Employee not found"}), 404

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE attendance SET check_out=%s WHERE id=%s AND employee_id=%s AND check_out IS NULL",
            (datetime.utcnow(), att_id, emp_id)
        )
        if cursor.rowcount == 0:
            return jsonify({"msg": "Invalid checkout attempt"}), 403

        conn.commit()
        return jsonify({"msg": "Checked out successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# -------------------------
# LIST ATTENDANCE
# -------------------------
@att_bp.route('/attendance', methods=['GET'])
@jwt_required()
def get_attendance():
    user_id = get_jwt_identity()
    emp_id = get_employee_id(user_id)
    if not emp_id:
        return jsonify({"error": "Employee not found"}), 404

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, check_in, check_out FROM attendance WHERE employee_id=%s ORDER BY id DESC",
            (emp_id,)
        )
        rows = cursor.fetchall()
        return jsonify(rows), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

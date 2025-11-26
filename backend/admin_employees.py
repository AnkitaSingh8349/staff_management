from database import get_connection

class EmployeeAdmin:
    def __init__(self, id=None, name=None, email=None, phone=None, position=None):
        self.id = id
        self.name = name
        self.email = email
        self.phone = phone
        self.position = position

    # ---------- LIST ALL ----------
    @staticmethod
    def list_all():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()

        cursor.close()
        conn.close()
        return [EmployeeAdmin(**r) for r in rows]

    # ---------- ADD EMPLOYEE ----------
    @staticmethod
    def add(data):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO employees (name, email, phone, position)
            VALUES (%s, %s, %s, %s)
        """, (data["name"], data["email"], data["phone"], data["position"]))

        conn.commit()
        cursor.close()
        conn.close()

    # ---------- UPDATE EMPLOYEE ----------
    @staticmethod
    def update(id, data):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE employees
            SET name=%s, email=%s, phone=%s, position=%s
            WHERE id=%s
        """, (data["name"], data["email"], data["phone"], data["position"], id))

        conn.commit()
        cursor.close()
        conn.close()

    # ---------- DELETE EMPLOYEE ----------
    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM employees WHERE id=%s", (id,))

        conn.commit()
        cursor.close()
        conn.close()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "position": self.position
        }

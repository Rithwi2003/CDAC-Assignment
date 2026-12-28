
from flask import Flask, request
import mysql.connector
import os
from dotenv import load_dotenv

app = Flask(__name__)

load_dotenv()


# Step 1: Connect to MySQL database
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


# Step 2: Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API",
        "application": "Employee Management API",
        "version": "1.0.0"
    }


# Step 3: Get all employees
@app.get("/employees")
def get_employees():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()

        return {"data": employees}

    finally:
        cursor.close()
        conn.close()


# Step 4: Get employee by ID
@app.get("/employees/<int:id>")
def get_employee(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM employees WHERE id = %s",
            (id,)
        )

        employee = cursor.fetchone()

        if employee:
            return {"data": employee}

        return {"message": "Employee not found"}, 404

    finally:
        cursor.close()
        conn.close()
# Step 5: Add a new employee
@app.post("/employees")
def add_employee():

    data = request.get_json()

    if not data:
        return {"message": "JSON data is required"}, 400

    name = data.get("name")
    city = data.get("city")
    department = data.get("department")

    if not name or not city or not department:
        return {
            "message": "Name, city and department are required"
        }, 400

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO employees (name, city, department)
            VALUES (%s, %s, %s)
        """

        values = (name, city, department)

        cursor.execute(query, values)
        conn.commit()

        new_id = cursor.lastrowid

        return {
            "message": "Employee added successfully",
            "employee_id": new_id
        }, 201

    finally:
        cursor.close()
        conn.close()
# Step 6: Update an employee
@app.put("/employees/<int:id>")
def update_employee(id):

    data = request.get_json()

    if not data:
        return {"message": "JSON data is required"}, 400

    name = data.get("name")
    city = data.get("city")
    department = data.get("department")

    if not name or not city or not department:
        return {
            "message": "Name, city and department are required"
        }, 400

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # Check whether employee exists
        cursor.execute(
            "SELECT id FROM employees WHERE id = %s",
            (id,)
        )

        employee = cursor.fetchone()

        if not employee:
            return {"message": "Employee not found"}, 404

        # Update employee details
        query = """
            UPDATE employees
            SET name = %s, city = %s, department = %s
            WHERE id = %s
        """

        values = (name, city, department, id)

        cursor.execute(query, values)
        conn.commit()

        return {
            "message": "Employee updated successfully"
        }, 200

    finally:
        cursor.close()
        conn.close()
# Step 7: Delete an employee
@app.delete("/employees/<int:id>")
def delete_employee(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # Check whether employee exists
        cursor.execute(
            "SELECT id FROM employees WHERE id = %s",
            (id,)
        )

        employee = cursor.fetchone()

        if not employee:
            return {"message": "Employee not found"}, 404

        # Delete employee
        cursor.execute(
            "DELETE FROM employees WHERE id = %s",
            (id,)
        )

        conn.commit()

        return {
            "message": "Employee deleted successfully"
        }, 200

    finally:
        cursor.close()
        conn.close()
if __name__ == "__main__":
    app.run(debug=True)

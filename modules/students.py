
import sqlite3
from database.db import create_connection


# 1. ADD STUDENT
def add_student(name, roll_number, department, year, email):

    conn = create_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO students
            (name, roll_number, department, year, email)
            VALUES (?, ?, ?, ?, ?)
        """, (name, roll_number, department, year, email))

        conn.commit()
        return "Student added successfully!"

    except sqlite3.IntegrityError:
        return "Roll number already exists!"

    finally:
        conn.close()


# 2. VIEW ALL STUDENTS
def view_students():

    conn = create_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
        ORDER BY student_id
    """)

    students = cursor.fetchall()

    conn.close()

    return students


# 3. UPDATE STUDENT
def update_student(student_id, name, department, year, email):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, department = ?, year = ?, email = ?
        WHERE student_id = ?
    """, (name, department, year, email, student_id))

    conn.commit()

    updated = cursor.rowcount

    conn.close()

    if updated > 0:
        return "Student updated successfully!"

    return "Student not found!"


# 4. DELETE STUDENT
def delete_student(student_id):

    conn = create_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            DELETE FROM students
            WHERE student_id = ?
        """, (student_id,))

        conn.commit()

        if cursor.rowcount > 0:
            return "Student deleted successfully!"

        return "Student not found!"

    except sqlite3.IntegrityError:
        return "Cannot delete student because attendance records exist."

    finally:
        conn.close()

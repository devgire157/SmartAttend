
from database.db import create_connection


# 1. GET ALL STUDENTS
def get_students():

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT student_id, name, roll_number
        FROM students
        ORDER BY roll_number
    """)

    students = cursor.fetchall()
    conn.close()

    return students


# 2. MARK ATTENDANCE
def mark_attendance(student_id, attendance_date, status):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attendance
        (student_id, attendance_date, status)
        VALUES (?, ?, ?)
        ON CONFLICT(student_id, attendance_date)
        DO UPDATE SET status = excluded.status
    """, (student_id, attendance_date, status))

    conn.commit()
    conn.close()

    return "Attendance saved successfully!"


# 3. VIEW ATTENDANCE
def view_attendance(attendance_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.roll_number,
            s.name,
            a.attendance_date,
            a.status
        FROM attendance a
        JOIN students s
        ON a.student_id = s.student_id
        WHERE a.attendance_date = ?
        ORDER BY s.roll_number
    """, (attendance_date,))

    records = cursor.fetchall()
    conn.close()

    return records


# 4. GET ATTENDANCE SUMMARY
def attendance_summary(attendance_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            status,
            COUNT(*)
        FROM attendance
        WHERE attendance_date = ?
        GROUP BY status
    """, (attendance_date,))

    summary = cursor.fetchall()
    conn.close()

    return summary

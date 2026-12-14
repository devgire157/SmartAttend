
from database.db import create_connection


# 1. DAILY ATTENDANCE SUMMARY
def get_daily_summary(attendance_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total_marked,
            SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END),
            SUM(CASE WHEN status = 'Absent' THEN 1 ELSE 0 END)
        FROM attendance
        WHERE attendance_date = ?
    """, (attendance_date,))

    result = cursor.fetchone()
    conn.close()

    return result


# 2. MONTHLY ATTENDANCE TREND
def get_monthly_trend(month):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            attendance_date,
            SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END)
                AS present,
            SUM(CASE WHEN status = 'Absent' THEN 1 ELSE 0 END)
                AS absent
        FROM attendance
        WHERE strftime('%Y-%m', attendance_date) = ?
        GROUP BY attendance_date
        ORDER BY attendance_date
    """, (month,))

    records = cursor.fetchall()
    conn.close()

    return records


# 3. INDIVIDUAL STUDENT ATTENDANCE PERCENTAGE
def get_student_stats():

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.student_id,
            s.name,
            s.roll_number,
            COUNT(a.attendance_id) AS total_classes,
            SUM(
                CASE WHEN a.status = 'Present'
                THEN 1 ELSE 0 END
            ) AS present_classes,
            ROUND(
                100.0 * SUM(
                    CASE WHEN a.status = 'Present'
                    THEN 1 ELSE 0 END
                ) / NULLIF(COUNT(a.attendance_id), 0),
                2
            ) AS attendance_percentage
        FROM students s
        LEFT JOIN attendance a
            ON s.student_id = a.student_id
        GROUP BY s.student_id
        ORDER BY attendance_percentage ASC
    """)

    records = cursor.fetchall()
    conn.close()

    return records
import pandas as pd

def export_attendance():
    conn = create_connection()

    query = """
        SELECT
            s.roll_number,
            s.name,
            s.department,
            s.year,
            a.attendance_date,
            a.status
        FROM attendance a
        JOIN students s
        ON a.student_id = s.student_id
        ORDER BY a.attendance_date DESC
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    return df

def get_date_range_summary(start_date, end_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.student_id,
            s.name,
            s.roll_number,
            COUNT(a.attendance_id) AS total_classes,
            SUM(
                CASE WHEN a.status = 'Present'
                THEN 1 ELSE 0 END
            ) AS present_classes,
            SUM(
                CASE WHEN a.status = 'Absent'
                THEN 1 ELSE 0 END
            ) AS absent_classes,
            ROUND(
                100.0 * SUM(
                    CASE WHEN a.status = 'Present'
                    THEN 1 ELSE 0 END
                ) / NULLIF(COUNT(a.attendance_id), 0),
                2
            ) AS attendance_percentage
        FROM students s
        LEFT JOIN attendance a
            ON s.student_id = a.student_id
            AND a.attendance_date BETWEEN ? AND ?
        GROUP BY s.student_id
        ORDER BY attendance_percentage ASC
    """, (start_date, end_date))

    records = cursor.fetchall()
    conn.close()

    return records

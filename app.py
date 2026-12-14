
import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

from database.db import create_tables

from modules.students import (
    add_student,
    view_students,
    update_student,
    delete_student
)

from modules.attendance import (
    get_students,
    mark_attendance,
    view_attendance
)

from modules.reports import (
    get_daily_summary,
    get_monthly_trend,
    get_student_stats,
    export_attendance,
    get_date_range_summary
)


# PAGE CONFIGURATION
st.set_page_config(
    page_title="SmartAttend",
    page_icon="🎓",
    layout="wide"
)

# INITIALIZE DATABASE
create_tables()

st.title("🎓 SmartAttend")
st.subheader("Automated Attendance Management System")


# SIDEBAR MENU
menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Add Student",
        "View Students",
        "Update Student",
        "Delete Student",
        "Mark Attendance",
        "View Attendance",
        "Analytics Dashboard"
    ]
)


# ADD STUDENT
if menu == "Add Student":

    st.header("Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")
        roll = st.text_input("Roll Number")
        department = st.text_input("Department")

        year = st.selectbox(
            "Academic Year",
            ["First Year", "Second Year", "Third Year", "Final Year"]
        )

        email = st.text_input("Email Address")

        submit = st.form_submit_button("Add Student")

        if submit:

            if name and roll and department:

                result = add_student(
                    name, roll, department, year, email
                )

                st.success(result)

            else:
                st.warning("Please fill all required fields.")


# VIEW STUDENTS
elif menu == "View Students":

    st.header("Registered Students")

    students = view_students()

    if students:

        df = pd.DataFrame(
            students,
            columns=[
                "Student ID",
                "Name",
                "Roll Number",
                "Department",
                "Year",
                "Email"
            ]
        )

        st.dataframe(df, use_container_width=True)

        st.info(f"Total Students: {len(students)}")

    else:
        st.warning("No students registered yet.")


# UPDATE STUDENT
elif menu == "Update Student":

    st.header("Update Student Details")

    students = view_students()

    if students:

        student_options = {
            f"{s[1]} ({s[2]})": s[0]
            for s in students
        }

        selected = st.selectbox(
            "Select Student",
            list(student_options.keys())
        )

        student_id = student_options[selected]

        student = next(
            s for s in students if s[0] == student_id
        )

        with st.form("update_student_form"):

            name = st.text_input("Name", value=student[1])

            department = st.text_input(
                "Department", value=student[3]
            )

            year = st.selectbox(
                "Academic Year",
                ["First Year", "Second Year", "Third Year", "Final Year"],
                index=[
                    "First Year",
                    "Second Year",
                    "Third Year",
                    "Final Year"
                ].index(student[4])
            )

            email = st.text_input(
                "Email", value=student[5] or ""
            )

            submit = st.form_submit_button("Update Student")

            if submit:

                if name and department:

                    result = update_student(
                        student_id, name, department, year, email
                    )

                    st.success(result)
                    st.rerun()

                else:
                    st.warning("Name and department are required.")

    else:
        st.warning("No students available to update.")


# DELETE STUDENT
elif menu == "Delete Student":

    st.header("Delete Student")

    students = view_students()

    if students:

        student_options = {
            f"{s[1]} ({s[2]})": s[0]
            for s in students
        }

        selected = st.selectbox(
            "Select Student to Delete",
            list(student_options.keys())
        )

        student_id = student_options[selected]

        if st.button("Delete Student", type="primary"):

            result = delete_student(student_id)

            if "successfully" in result:
                st.success(result)
            else:
                st.error(result)

            st.rerun()

    else:
        st.warning("No students available to delete.")


# MARK ATTENDANCE
elif menu == "Mark Attendance":

    st.header("📋 Mark Daily Attendance")

    selected_date = st.date_input("Select Attendance Date")

    students = get_students()

    if students:

        st.write("Mark each student's attendance:")

        with st.form("attendance_form"):

            attendance_data = {}

            for student in students:

                student_id, name, roll = student

                status = st.radio(
                    f"{name} ({roll})",
                    ["Present", "Absent"],
                    horizontal=True,
                    key=f"attendance_{student_id}"
                )

                attendance_data[student_id] = status

            submit = st.form_submit_button("Save Attendance")

            if submit:

                for student_id, status in attendance_data.items():

                    mark_attendance(
                        student_id,
                        str(selected_date),
                        status
                    )

                st.success("Attendance saved successfully!")

    else:
        st.warning("Please add students first.")


# VIEW ATTENDANCE
elif menu == "View Attendance":

    st.header("📊 Attendance Records")

    selected_date = st.date_input(
        "Select Date",
        key="view_date"
    )

    records = view_attendance(str(selected_date))

    if records:

        df = pd.DataFrame(
            records,
            columns=["Roll Number", "Name", "Date", "Status"]
        )

        st.dataframe(df, use_container_width=True)

        present = sum(1 for r in records if r[3] == "Present")
        absent = sum(1 for r in records if r[3] == "Absent")

        col1, col2 = st.columns(2)

        col1.metric("Present Students", present)
        col2.metric("Absent Students", absent)

    else:
        st.info("No attendance records found for this date.")


# ANALYTICS DASHBOARD
elif menu == "Analytics Dashboard":

    st.header("📊 Attendance Analytics Dashboard")

    # SELECT DATE
    selected_date = st.date_input(
        "Select Dashboard Date",
        key="analytics_date"
    )

    date_string = str(selected_date)

    # DAILY SUMMARY
    total_students = len(view_students())

    summary = get_daily_summary(date_string)

    total_marked = summary[0] or 0
    present = summary[1] or 0
    absent = summary[2] or 0

    if total_marked > 0:
        attendance_percentage = round(
            (present / total_marked) * 100, 2
        )
    else:
        attendance_percentage = 0

    st.subheader("Daily Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", total_students)
    col2.metric("Present Today", present)
    col3.metric("Absent Today", absent)
    col4.metric("Attendance Rate", f"{attendance_percentage}%")

    if total_marked == 0:
        st.info("No attendance records for this date.")

    # DAILY PIE CHART
    if total_marked > 0:

        st.subheader("Present vs Absent")

        daily_data = pd.DataFrame({
            "Status": ["Present", "Absent"],
            "Count": [present, absent]
        })

        fig = px.pie(
            daily_data,
            names="Status",
            values="Count",
            title="Daily Attendance Distribution",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

    # MONTHLY ATTENDANCE TREND
    st.divider()

    st.subheader("Monthly Attendance Trend")

    month = selected_date.strftime("%Y-%m")

    monthly_records = get_monthly_trend(month)

    if monthly_records:

        monthly_df = pd.DataFrame(
            monthly_records,
            columns=["Date", "Present", "Absent"]
        )

        fig = px.line(
            monthly_df,
            x="Date",
            y=["Present", "Absent"],
            markers=True,
            title=f"Attendance Trend - {month}"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No monthly attendance data available.")

    
    # DATE RANGE ANALYSIS
    st.divider()
    st.subheader("📅 Date Range Attendance Analysis")

    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Start Date",
            key="start_date"
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            key="end_date"
        )

    if start_date > end_date:

        st.error("Start date cannot be after end date.")

    else:

        range_records = get_date_range_summary(
            str(start_date),
            str(end_date)
        )

        if range_records:

            range_df = pd.DataFrame(
                range_records,
                columns=[
                    "Student ID",
                    "Name",
                    "Roll Number",
                    "Total Classes",
                    "Present Classes",
                    "Absent Classes",
                    "Attendance Percentage"
                ]
            )

            range_df["Attendance Percentage"] = (
                range_df["Attendance Percentage"].fillna(0)
            )

            total_classes = range_df["Total Classes"].sum()
            total_present = range_df["Present Classes"].sum()
            total_absent = range_df["Absent Classes"].sum()

            overall_percentage = (
                round((total_present / total_classes) * 100, 2)
                if total_classes > 0 else 0
            )

            st.subheader("Attendance Summary")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Attendance Records", int(total_classes))
            col2.metric("Present", int(total_present))
            col3.metric("Absent", int(total_absent))
            col4.metric("Attendance Rate", f"{overall_percentage}%")

            st.subheader("Individual Student Performance")

            st.dataframe(
                range_df,
                use_container_width=True,
                hide_index=True
            )

            # LOW ATTENDANCE ALERT
            st.divider()
            st.subheader("⚠️ Low Attendance Alert")

            low_attendance = range_df[
                (range_df["Total Classes"] > 0) &
                (range_df["Attendance Percentage"] < 75)
            ]

            if not low_attendance.empty:

                st.warning(
                    f"{len(low_attendance)} students have attendance below 75%."
                )

                st.dataframe(
                    low_attendance,
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.success(
                    "All students with recorded attendance are above 75%."
                )

        else:
            st.info("No student records available.")

    # EXPORT ATTENDANCE REPORT
    st.divider()

    st.subheader("📥 Export Attendance Report")

    export_df = export_attendance()

    if not export_df.empty:

        output = BytesIO()

        with pd.ExcelWriter(output, engine="openpyxl") as writer:

            export_df.to_excel(
                writer,
                index=False,
                sheet_name="Attendance"
            )

        st.download_button(
            label="Download Excel Report",
            data=output.getvalue(),
            file_name="SmartAttend_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:
        st.info("No attendance records available for export.")

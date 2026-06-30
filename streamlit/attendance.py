import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# Database Connection
conn = sqlite3.connect("attendance.db", check_same_thread=False)
cursor = conn.cursor()

# Create Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_no TEXT UNIQUE NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    attendance_date TEXT,
    status TEXT,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")

conn.commit()

# -------------------------
# Helper Functions
# -------------------------

def add_student(name, roll_no):
    try:
        cursor.execute(
            "INSERT INTO students (name, roll_no) VALUES (?, ?)",
            (name, roll_no)
        )
        conn.commit()
        return True
    except:
        return False


def get_students():
    return pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )


def mark_attendance(student_id, status):
    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
    INSERT INTO attendance
    (student_id, attendance_date, status)
    VALUES (?, ?, ?)
    """, (student_id, today, status))

    conn.commit()


def get_attendance():
    query = """
    SELECT
        s.name,
        s.roll_no,
        a.attendance_date,
        a.status
    FROM attendance a
    JOIN students s
    ON a.student_id = s.id
    ORDER BY a.attendance_date DESC
    """

    return pd.read_sql_query(query, conn)


# -------------------------
# Streamlit UI
# -------------------------

st.set_page_config(
    page_title="Attendance Management System",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Attendance Management System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Dashboard",
        "Add Student",
        "Mark Attendance",
        "Attendance Records"
    ]
)

# Dashboard
if menu == "Dashboard":

    st.header("Dashboard")

    students_df = get_students()
    attendance_df = get_attendance()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Students",
            len(students_df)
        )

    with col2:
        st.metric(
            "Attendance Entries",
            len(attendance_df)
        )

    st.subheader("Recent Attendance")

    if not attendance_df.empty:
        st.dataframe(attendance_df.head(10))
    else:
        st.info("No attendance records found.")


# Add Student
elif menu == "Add Student":

    st.header("Add Student")

    with st.form("student_form"):
        name = st.text_input("Student Name")
        roll_no = st.text_input("Roll Number")

        submitted = st.form_submit_button("Add Student")

        if submitted:

            if name and roll_no:

                if add_student(name, roll_no):
                    st.success("Student Added Successfully")
                else:
                    st.error("Roll Number Already Exists")

            else:
                st.warning("Please fill all fields")


# Mark Attendance
elif menu == "Mark Attendance":

    st.header("Mark Attendance")

    students = get_students()

    if students.empty:
        st.warning("Add students first.")
    else:

        selected_roll = st.selectbox(
            "Select Student",
            students["roll_no"]
        )

        student_row = students[
            students["roll_no"] == selected_roll
        ]

        student_id = int(student_row.iloc[0]["id"])
        student_name = student_row.iloc[0]["name"]

        st.write(f"Student: **{student_name}**")

        status = st.radio(
            "Attendance Status",
            ["Present", "Absent"]
        )

        if st.button("Submit Attendance"):
            mark_attendance(student_id, status)
            st.success("Attendance Marked Successfully")


# Attendance Records
elif menu == "Attendance Records":

    st.header("Attendance Records")

    attendance_df = get_attendance()

    if attendance_df.empty:
        st.info("No records available.")
    else:
        st.dataframe(
            attendance_df,
            use_container_width=True
        )

        csv = attendance_df.to_csv(index=False)

        st.download_button(
            label="Download CSV",
            data=csv,
            file_name="attendance_report.csv",
            mime="text/csv"
        )
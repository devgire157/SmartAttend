# SmartAttend – Automated Attendance Management System

SmartAttend is a Python-based attendance management system developed using Streamlit and SQLite. It helps manage student records, mark daily attendance, monitor attendance percentages, and generate attendance reports through an interactive dashboard.

## Features

- **Student Management:** Add, view, update, and delete student records.
- **Attendance Management:** Mark students as Present or Absent.
- **Duplicate Prevention:** Prevent duplicate attendance entries for the same student on the same date.
- **Daily Attendance Summary:** View total attendance records, present students, and absent students.
- **Monthly Attendance Trends:** Analyze attendance patterns over time.
- **Date Range Analysis:** Filter attendance records between selected dates.
- **Student Performance:** Calculate individual attendance percentages.
- **Low Attendance Alerts:** Identify students whose attendance is below 75%.
- **Excel Export:** Export attendance records into Excel format.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application interface |
| SQLite | Database management |
| SQL | Database queries |
| Pandas | Data manipulation |
| Plotly | Interactive charts |
| OpenPyXL | Excel file support |

## Project Structure

```text
SmartAttend/
│
├── app.py
│
├── database/
│   └── db.py
│
├── modules/
│   ├── students.py
│   ├── attendance.py
│   ├── reports.py
│   └── alerts.py
│
├── reports/
│   └── requirements.txt
│
├── test_students.py
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/devgire157/SmartAttend.git
```

### 2. Open the project folder

```bash
cd SmartAttend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install streamlit pandas plotly openpyxl
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Database

SmartAttend uses SQLite to store student and attendance information.

The database contains two main tables:

- **Students:** Stores student details such as name, roll number, department, year, and email.
- **Attendance:** Stores student attendance dates and statuses.

The database is created automatically when the application initializes.

## Future Enhancements

- Student-wise attendance reports.
- Authentication and role-based access.
- Improved dashboard design.
- Additional reporting and filtering options.

## Author

**Savita Devgire**

B.Tech Computer Engineering Student

GitHub: [@devgire157](https://github.com/devgire157)

---

If you find this project useful, feel free to explore the repository!
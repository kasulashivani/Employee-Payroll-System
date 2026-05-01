# 💼 Employee Payroll Management System

A comprehensive Flask-based web application demonstrating Database Management System (DBMS) concepts with MySQL, featuring SQL operations like SELECT, INSERT, UPDATE, JOIN, and aggregate functions.

---

## 📋 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Database Schema](#database-schema)
- [Installation Guide](#installation-guide)
- [SQL Operations Demonstrated](#sql-operations-demonstrated)
- [Project Structure](#project-structure)
- [Usage Guide](#usage-guide)
- [Screenshots](#screenshots)

---

## ✨ Features

- 👥 **Employee Management**: View and manage employee records
- 💰 **Payroll Processing**: Add and track payroll entries with automatic net pay calculation
- 📊 **SQL JOINs**: Display combined employee and payroll data using INNER JOIN
- 📈 **Reports & Analytics**: Department-wise payroll summaries using GROUP BY
- 📅 **Attendance Tracking**: Monitor employee attendance with status indicators
- 🎨 **Responsive UI**: Clean Bootstrap 5 interface
- 🔄 **CRUD Operations**: Complete Create, Read, Update operations

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| **Flask** | Web framework |
| **MySQL** | Relational database |
| **Bootstrap 5** | Frontend styling |
| **Jinja2** | Template engine |
| **mysql-connector-python** | Database driver |
| **python-dotenv** | Environment management |

---
## 🗄️ Database Schema

### ER Diagram

```
EMPLOYEES (1) ──< (N) ATTENDANCE
EMPLOYEES (1) ──< (N) PAYROLL
```

### Tables

#### 1. employees
```sql
employee_id (PK) | first_name | last_name | email | phone | 
hire_date | department | position | base_salary | created_at
```

#### 2. attendance
```sql
attendance_id (PK) | employee_id (FK) | attendance_date | 
status | hours_worked | remarks
```

#### 3. payroll
```sql
payroll_id (PK) | employee_id (FK) | pay_period_start | 
pay_period_end | basic_pay | allowances | deductions | 
net_pay | payment_date | status | created_at
```

---

## 📥 Installation Guide

### Prerequisites
- Python 3.8 or higher
- MySQL Server 8.0 or higher
- pip (Python package manager)

### Step 1: Clone/Download Project
```bash
# Navigate to your desired location
cd /path/to/your/projects

# The project folder should be named: employee_paylist
```

### Step 2: Set Up Virtual Environment
```bash
cd employee_paylist
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up MySQL Database
```bash
# Open MySQL command line or MySQL Workbench
mysql -u root -p

# Run the database.sql file
source /path/to/employee_paylist/database.sql

# OR copy-paste the SQL commands from database.sql
```

### Step 5: Configure Environment Variables
Create a `.env` file in the `employee_paylist` folder:
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=payroll_db
SECRET_KEY=your-secret-key-12345
```

### Step 6: Run the Application
```bash
python app.py
```

Open your browser and visit: **http://127.0.0.1:5000**

---

## 🔍 SQL Operations Demonstrated

### 1. SELECT Query
```python
# Get all employees
SELECT * FROM employees ORDER BY employee_id;
```

### 2. INSERT Query
```python
# Add new payroll entry
INSERT INTO payroll (employee_id, pay_period_start, ...) 
VALUES (%s, %s, ...);
```

### 3. UPDATE Query
```python
# Update payroll status
UPDATE payroll SET status = 'Paid' WHERE payroll_id = %s;
```

### 4. INNER JOIN
```python
# Get payroll with employee details
SELECT p.*, e.first_name, e.last_name, e.department
FROM payroll p
INNER JOIN employees e ON p.employee_id = e.employee_id;
```

### 5. AGGREGATE Functions with GROUP BY
```python
# Department-wise payroll summary
SELECT e.department, 
       COUNT(p.payroll_id) as payroll_count,
       SUM(p.net_pay) as total_payroll,
       AVG(p.net_pay) as avg_payroll
FROM employees e
JOIN payroll p ON e.employee_id = p.employee_id
GROUP BY e.department;
```

### 6. WHERE Clause
```python
# Get employee by ID
SELECT * FROM employees WHERE employee_id = %s;
```

---

## 📁 Project Structure

```
employee_paylist/
│
├── app.py                  # Main Flask application with routes
├── models.py               # Database models and SQL operations
├── database.sql            # Database schema and sample data
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (create this)
├── README.md              # Project documentation
│
├── templates/             # Jinja2 HTML templates
│   ├── base.html         # Base template with navigation
│   ├── employees.html    # Employee list view
│   ├── employee_detail.html  # Individual employee details
│   ├── payroll.html      # Payroll records with JOIN
│   ├── add_payroll.html  # Add new payroll form
│   └── reports.html      # Analytics and reports
│
└── static/               # Static files
    └── style.css         # Custom CSS styles
```

---

## 📖 Usage Guide

### 1. View Employees
- Navigate to **Employees** tab
- Click **View Details** to see individual employee information

### 2. Add Payroll Entry
- Go to **Add Payroll** tab
- Select employee from dropdown
- Enter pay period dates
- Fill in basic pay, allowances, and deductions
- Net pay is calculated automatically
- Click **Add Payroll Entry**

### 3. View Payroll Records
- Navigate to **Payroll** tab
- See all payroll entries with employee names (using JOIN)
- Click **Mark Paid** to update status

### 4. View Reports
- Go to **Reports** tab
- See department-wise payroll summaries
- View aggregate statistics

---

## 🎓 Learning Objectives

This project demonstrates:
- ✅ Database design and normalization
- ✅ Foreign key relationships
- ✅ SQL JOIN operations
- ✅ CRUD operations
- ✅ Aggregate functions (SUM, AVG, COUNT)
- ✅ GROUP BY clauses
- ✅ WHERE conditions
- ✅ Flask web framework
- ✅ MVC architecture pattern
- ✅ Environment variable management
- ✅ Frontend-backend integration

---

## 🐛 Troubleshooting

### Database Connection Error
```
Error: Can't connect to MySQL server
Solution: Check if MySQL is running and credentials in .env are correct
```

### Module Not Found Error
```
Error: No module named 'flask'
Solution: Activate virtual environment and run: pip install -r requirements.txt
```

### Port Already in Use
```
Error: Address already in use
Solution: Change port in app.py: app.run(debug=True, port=5001)
```

---

## 📝 Sample Queries for Testing

```sql
-- View all employees with their total payroll
SELECT e.first_name, e.last_name, SUM(p.net_pay) as total_earned
FROM employees e
LEFT JOIN payroll p ON e.employee_id = p.employee_id
GROUP BY e.employee_id;

-- Find employees with pending payroll
SELECT e.first_name, e.last_name, p.net_pay
FROM employees e
JOIN payroll p ON e.employee_id = p.employee_id
WHERE p.status = 'Pending';

-- Calculate average salary by department
SELECT department, AVG(base_salary) as avg_salary
FROM employees
GROUP BY department
ORDER BY avg_salary DESC;
```

---

## 👨‍💻 Author

**DBMS Project**  
Employee Payroll Management System

---

## 📄 License

This project is created for educational purposes as part of DBMS coursework.

---

## 🙏 Acknowledgments

- Flask Documentation
- MySQL Documentation
- Bootstrap Framework
- Python mysql-connector documentation

---
# 1. Create folder structure
mkdir employee_paylist
cd employee_paylist
mkdir templates static

# 2. Create all files (copy content from above for each file)

# 3. Install dependencies
python -m venv venv
venv\Scripts\activate  # Windows
pip install Flask mysql-connector-python python-dotenv

# 4. Setup MySQL database
mysql -u root -p < database.sql

# 5. Create .env file with your credentials

# 6. Run application
python app.py

# 7. Open browser
# http://127.0.0.1:5000


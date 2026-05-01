CREATE DATABASE IF NOT EXISTS payroll_db;
USE payroll_db;

CREATE TABLE IF NOT EXISTS employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    hire_date DATE NOT NULL,
    department VARCHAR(50),
    position VARCHAR(50),
    base_salary DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_department (department),
    INDEX idx_email (email)
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present', 'Absent', 'Half-Day', 'Leave') NOT NULL,
    hours_worked DECIMAL(4, 2) DEFAULT 0,
    remarks TEXT,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE,
    UNIQUE KEY unique_attendance (employee_id, attendance_date),
    INDEX idx_attendance_date (attendance_date)
);

CREATE TABLE IF NOT EXISTS payroll (
    payroll_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    pay_period_start DATE NOT NULL,
    pay_period_end DATE NOT NULL,
    basic_pay DECIMAL(10, 2) NOT NULL,
    allowances DECIMAL(10, 2) DEFAULT 0,
    deductions DECIMAL(10, 2) DEFAULT 0,
    net_pay DECIMAL(10, 2) NOT NULL,
    payment_date DATE,
    status ENUM('Pending', 'Paid') DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE,
    INDEX idx_pay_period (pay_period_start, pay_period_end),
    INDEX idx_status (status)
);

-- Insert Sample Employees
INSERT INTO employees (first_name, last_name, email, phone, hire_date, department, position, base_salary) VALUES
('John', 'Doe', 'john.doe@company.com', '555-0101', '2023-01-15', 'IT', 'Software Engineer', 75000.00),
('Jane', 'Smith', 'jane.smith@company.com', '555-0102', '2023-03-20', 'HR', 'HR Manager', 65000.00),
('Mike', 'Johnson', 'mike.johnson@company.com', '555-0103', '2023-06-10', 'Finance', 'Accountant', 60000.00),
('Sarah', 'Williams', 'sarah.williams@company.com', '555-0104', '2023-08-05', 'IT', 'DevOps Engineer', 70000.00),
('Robert', 'Brown', 'robert.brown@company.com', '555-0105', '2024-01-10', 'Marketing', 'Marketing Manager', 68000.00);

-- Insert Sample Attendance Records
INSERT INTO attendance (employee_id, attendance_date, status, hours_worked, remarks) VALUES
(1, '2024-11-01', 'Present', 8.00, 'Regular day'),
(1, '2024-11-02', 'Present', 8.00, 'Regular day'),
(1, '2024-11-03', 'Present', 8.00, 'Regular day'),
(2, '2024-11-01', 'Present', 8.00, 'Regular day'),
(2, '2024-11-02', 'Half-Day', 4.00, 'Medical appointment'),
(2, '2024-11-03', 'Present', 8.00, 'Regular day'),
(3, '2024-11-01', 'Present', 8.00, 'Regular day'),
(3, '2024-11-02', 'Present', 8.00, 'Regular day'),
(3, '2024-11-03', 'Leave', 0.00, 'Sick leave'),
(4, '2024-11-01', 'Present', 8.00, 'Regular day'),
(4, '2024-11-02', 'Present', 9.00, 'Overtime'),
(4, '2024-11-03', 'Present', 8.00, 'Regular day');

-- Insert Sample Payroll Records
INSERT INTO payroll (employee_id, pay_period_start, pay_period_end, basic_pay, allowances, deductions, net_pay, payment_date, status) VALUES
(1, '2024-10-01', '2024-10-31', 6250.00, 500.00, 450.00, 6300.00, '2024-11-05', 'Paid'),
(2, '2024-10-01', '2024-10-31', 5416.67, 400.00, 380.00, 5436.67, '2024-11-05', 'Paid'),
(3, '2024-10-01', '2024-10-31', 5000.00, 350.00, 320.00, 5030.00, '2024-11-05', 'Paid'),
(4, '2024-10-01', '2024-10-31', 5833.33, 450.00, 400.00, 5883.33, '2024-11-05', 'Paid'),
(1, '2024-11-01', '2024-11-30', 6250.00, 500.00, 450.00, 6300.00, NULL, 'Pending'),
(2, '2024-11-01', '2024-11-30', 5416.67, 400.00, 380.00, 5436.67, NULL, 'Pending');

-- Query 1: View all employees
-- SELECT * FROM employees;

-- Query 2: JOIN - Employee with their payroll
-- SELECT e.first_name, e.last_name, p.net_pay, p.status 
-- FROM employees e 
-- INNER JOIN payroll p ON e.employee_id = p.employee_id;

-- Query 3: Aggregate - Total payroll by department
-- SELECT e.department, SUM(p.net_pay) as total_payroll
-- FROM employees e
-- JOIN payroll p ON e.employee_id = p.employee_id
-- GROUP BY e.department;

-- Query 4: Attendance summary for an employee
-- SELECT e.first_name, a.attendance_date, a.status, a.hours_worked
-- FROM employees e
-- JOIN attendance a ON e.employee_id = a.employee_id
-- WHERE e.employee_id = 1
-- ORDER BY a.attendance_date DESC;

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Database:
    '''Database connection and operations handler'''
    
    @staticmethod
    def get_connection():
        '''Create and return database connection'''
        try:
            connection = mysql.connector.connect(
                host=os.getenv('DB_HOST'),
                user=os.getenv('DB_USER'),
                password=os.getenv('DB_PASSWORD'),
                database=os.getenv('DB_NAME')
            )
            return connection
        except Error as e:
            print(f"Error connecting to database: {e}")
            return None
    
    @staticmethod
    def execute_query(query, params=None, fetch=False):
        '''Execute a query and return results if fetch=True'''
        connection = Database.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            
            if fetch:
                result = cursor.fetchall()
                return result
            else:
                connection.commit()
                return cursor.lastrowid
        except Error as e:
            print(f"Query error: {e}")
            connection.rollback()
            return None
        finally:
            cursor.close()
            connection.close()

class Employee:
    '''Employee model with database operations'''
    
    @staticmethod
    def get_all():
        '''SELECT: Get all employees'''
        query = '''
            SELECT employee_id, first_name, last_name, email, phone, 
                   hire_date, department, position, base_salary
            FROM employees
            ORDER BY employee_id
        '''
        return Database.execute_query(query, fetch=True)
    
    @staticmethod
    def get_by_id(employee_id):
        '''SELECT: Get employee by ID'''
        query = "SELECT * FROM employees WHERE employee_id = %s"
        result = Database.execute_query(query, (employee_id,), fetch=True)
        return result[0] if result else None
    
    @staticmethod
    def add(data):
        '''INSERT: Add new employee'''
        query = '''
            INSERT INTO employees 
            (first_name, last_name, email, phone, hire_date, department, position, base_salary)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        '''
        params = (
            data['first_name'], data['last_name'], data['email'], 
            data['phone'], data['hire_date'], data['department'], 
            data['position'], data['base_salary']
        )
        return Database.execute_query(query, params)
    
    @staticmethod
    def get_by_department(department):
        '''SELECT with WHERE: Get employees by department'''
        query = "SELECT * FROM employees WHERE department = %s"
        return Database.execute_query(query, (department,), fetch=True)

class Payroll:
    '''Payroll model with database operations'''
    
    @staticmethod
    def get_all_with_employees():
        '''INNER JOIN: Get all payroll records with employee details'''
        query = '''
            SELECT 
                p.payroll_id, p.pay_period_start, p.pay_period_end,
                p.basic_pay, p.allowances, p.deductions, p.net_pay,
                p.payment_date, p.status,
                e.employee_id, e.first_name, e.last_name, 
                e.department, e.position
            FROM payroll p
            INNER JOIN employees e ON p.employee_id = e.employee_id
            ORDER BY p.payroll_id DESC
        '''
        return Database.execute_query(query, fetch=True)
    
    @staticmethod
    def get_by_employee(employee_id):
        '''JOIN with WHERE: Get payroll records for specific employee'''
        query = '''
            SELECT 
                p.*, 
                e.first_name, e.last_name, e.department, e.position
            FROM payroll p
            INNER JOIN employees e ON p.employee_id = e.employee_id
            WHERE p.employee_id = %s
            ORDER BY p.pay_period_start DESC
        '''
        return Database.execute_query(query, (employee_id,), fetch=True)
    
    @staticmethod
    def add(data):
        '''INSERT: Add new payroll entry'''
        query = '''
            INSERT INTO payroll 
            (employee_id, pay_period_start, pay_period_end, basic_pay, 
             allowances, deductions, net_pay, payment_date, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        '''
        params = (
            data['employee_id'], data['pay_period_start'], data['pay_period_end'],
            data['basic_pay'], data['allowances'], data['deductions'],
            data['net_pay'], data['payment_date'], data['status']
        )
        return Database.execute_query(query, params)
    
    @staticmethod
    def update_status(payroll_id, status):
        '''UPDATE: Update payroll status'''
        query = "UPDATE payroll SET status = %s WHERE payroll_id = %s"
        return Database.execute_query(query, (status, payroll_id))
    
    @staticmethod
    def get_total_by_department():
        '''AGGREGATE with GROUP BY: Calculate total payroll per department'''
        query = '''
            SELECT 
                e.department, 
                COUNT(p.payroll_id) as payroll_count,
                SUM(p.net_pay) as total_payroll,
                AVG(p.net_pay) as avg_payroll
            FROM employees e
            INNER JOIN payroll p ON e.employee_id = p.employee_id
            GROUP BY e.department
            ORDER BY total_payroll DESC
        '''
        return Database.execute_query(query, fetch=True)

class Attendance:
    '''Attendance model with database operations'''
    
    @staticmethod
    def get_by_employee(employee_id, limit=10):
        '''SELECT with LIMIT: Get attendance records for employee'''
        query = '''
            SELECT * FROM attendance 
            WHERE employee_id = %s 
            ORDER BY attendance_date DESC 
            LIMIT %s
        '''
        return Database.execute_query(query, (employee_id, limit), fetch=True)
    
    @staticmethod
    def add(data):
        '''INSERT: Add attendance record'''
        query = '''
            INSERT INTO attendance 
            (employee_id, attendance_date, status, hours_worked, remarks)
            VALUES (%s, %s, %s, %s, %s)
        '''
        params = (
            data['employee_id'], data['attendance_date'], 
            data['status'], data['hours_worked'], data['remarks']
        )
        return Database.execute_query(query, params)



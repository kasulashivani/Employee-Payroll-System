from flask import Flask, render_template, request, redirect, url_for, flash
from models import Employee, Payroll, Attendance
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

@app.route('/')
def index():
    '''Home page - redirect to employees'''
    return redirect(url_for('employees'))

@app.route('/employees')
def employees():
    '''Display all employees - Demonstrates SELECT query'''
    employees_list = Employee.get_all()
    return render_template('employees.html', employees=employees_list)

@app.route('/employee/<int:employee_id>')
def employee_detail(employee_id):
    '''Display employee details with payroll and attendance history'''
    employee = Employee.get_by_id(employee_id)
    if not employee:
        flash('Employee not found!', 'danger')
        return redirect(url_for('employees'))
    
    payroll_records = Payroll.get_by_employee(employee_id)
    attendance_records = Attendance.get_by_employee(employee_id)
    
    return render_template('employee_detail.html', 
                         employee=employee,
                         payroll_records=payroll_records,
                         attendance_records=attendance_records)

@app.route('/payroll')
def payroll():
    '''Display all payroll records - Demonstrates INNER JOIN'''
    payroll_list = Payroll.get_all_with_employees()
    return render_template('payroll.html', payroll=payroll_list)

@app.route('/payroll/add', methods=['GET', 'POST'])
def add_payroll():
    '''Add new payroll entry - Demonstrates INSERT query'''
    if request.method == 'POST':
        # Calculate net pay
        basic_pay = float(request.form['basic_pay'])
        allowances = float(request.form['allowances'])
        deductions = float(request.form['deductions'])
        net_pay = basic_pay + allowances - deductions
        
        data = {
            'employee_id': request.form['employee_id'],
            'pay_period_start': request.form['pay_period_start'],
            'pay_period_end': request.form['pay_period_end'],
            'basic_pay': basic_pay,
            'allowances': allowances,
            'deductions': deductions,
            'net_pay': net_pay,
            'payment_date': request.form['payment_date'] or None,
            'status': request.form['status']
        }
        
        result = Payroll.add(data)
        if result:
            flash('Payroll entry added successfully!', 'success')
            return redirect(url_for('payroll'))
        else:
            flash('Error adding payroll entry.', 'danger')
    
    employees_list = Employee.get_all()
    return render_template('add_payroll.html', employees=employees_list)

@app.route('/payroll/update/<int:payroll_id>/<status>')
def update_payroll_status(payroll_id, status):
    '''Update payroll status - Demonstrates UPDATE query'''
    result = Payroll.update_status(payroll_id, status)
    if result is not None:
        flash(f'Payroll status updated to {status}!', 'success')
    else:
        flash('Error updating payroll status.', 'danger')
    return redirect(url_for('payroll'))

@app.route('/reports')
def reports():
    '''Display payroll reports - Demonstrates AGGREGATE functions'''
    dept_summary = Payroll.get_total_by_department()
    return render_template('reports.html', summary=dept_summary)

if __name__ == '__main__':
    app.run(debug=True)
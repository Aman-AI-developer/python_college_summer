#Question- Write a program to Create mini employee management system.
class Employee:
    def __init__(self, emp_id, name, position, salary):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary

class EmployeeManagementSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def remove_employee(self, employee):
        self.employees.remove(employee)

    def display_employees(self):
        for employee in self.employees:
            print(f"ID: {employee.emp_id}, Name: {employee.name}, Position: {employee.position}, Salary: {employee.salary}")
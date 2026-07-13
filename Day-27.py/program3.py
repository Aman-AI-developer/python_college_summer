#Question- Write a program to Create salary management system
class Salary:
    def __init__(self, base_salary, bonus, deductions):
        self.base_salary = base_salary
        self.bonus = bonus
        self.deductions = deductions

class SalaryManagementSystem:
    def __init__(self):
        self.salaries = []

    def add_salary(self, salary):
        self.salaries.append(salary)

    def remove_salary(self, salary):
        self.salaries.remove(salary)

    def display_salaries(self):
        for salary in self.salaries:
            print(f"Base Salary: {salary.base_salary}, Bonus: {salary.bonus}, Deductions: {salary.deductions}")
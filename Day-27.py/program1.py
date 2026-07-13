#Question- Write a program to Create student record management system
class Student:
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id

class StudentRecordManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student):
        self.students.remove(student)

    def display_students(self):
        for student in self.students:
            print(f"Name: {student.name}, Age: {student.age}, ID: {student.student_id}")
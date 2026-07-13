#Question- Write a program to Create student record system using arrays and strings.
class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade
class StudentRecordSystem:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student):
        self.students.remove(student)

    def display_students(self):
        for student in self.students:
            print(f"ID: {student.student_id}, Name: {student.name}, Age: {student.age}, Grade: {student.grade}")        
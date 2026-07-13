#Question- Write a program to Create marksheet generation system
class Marksheet:
    def __init__(self, student_name, subjects):
        self.student_name = student_name
        self.subjects = subjects

class MarksheetGenerationSystem:
    def __init__(self):
        self.marksheets = []

    def add_marksheet(self, marksheet):
        self.marksheets.append(marksheet)

    def remove_marksheet(self, marksheet):
        self.marksheets.remove(marksheet)

    def display_marksheets(self):
        for marksheet in self.marksheets:
            print(f"Student Name: {marksheet.student_name}")
            for subject, grade in marksheet.subjects.items():
                print(f"  {subject}: {grade}")
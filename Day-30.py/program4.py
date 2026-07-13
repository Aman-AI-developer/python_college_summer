#Question- Write a program to Develop complete mini project using arrays, strings and functions.
class   MiniProject:
    def __init__(self):
        self.data = []

    def add_data(self, item):
        self.data.append(item)

    def remove_data(self, item):
        if item in self.data:
            self.data.remove(item)
        else:
            print(f"{item} not found in the data.")

    def display_data(self):
        for item in self.data:
            print(item)
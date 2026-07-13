#Question- Write a program to Create menu-driven array operations system.
def create_array():
    size = int(input("Enter the size of the array: "))
    array = []
    for i in range(size):
        element = int(input(f"Enter element {i + 1}: "))
        array.append(element)
    return array

def display_array(array):
    print("Array elements:", array)
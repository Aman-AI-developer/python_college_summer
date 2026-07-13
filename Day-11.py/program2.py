#Question- Write a program to Write function to find maximum
def find_maximum(a, b):
    if a > b:
        return a
    else:
        return b

# Example usage
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
result = find_maximum(a, b)
print("The maximum is:", result)
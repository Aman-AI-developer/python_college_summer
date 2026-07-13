#Question- Write a program to Write function to find factorial
def find_factorial(n):
    if n == 0:
        return 1
    else:
        return n * find_factorial(n-1)

# Example usage
num = int(input("Enter a number: "))
result = find_factorial(num)
print("The factorial of", num, "is:", result)
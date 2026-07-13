#Question- Write a program to Write function for Fibonacci.
def fibonacci(n):
    fib_sequence = []
    a, b = 0, 1
    for _ in range(n):
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence

# Example usage
num = int(input("Enter the number of terms for Fibonacci sequence: "))
result = fibonacci(num)
print("Fibonacci sequence:")
print(result)
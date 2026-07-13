#Question- WAP to generate fibonacci series up to n terms
n_terms = int(input("Enter the number of terms: "))

# First two terms
a, b = 0, 1

print("Fibonacci series:")
for _ in range(n_terms):
    print(a, end=" ")
    a, b = b, a + b
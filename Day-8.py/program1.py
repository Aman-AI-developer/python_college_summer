#Question- Write a program to Print half pyramid pattern
n = int(input("Enter the number of rows for the half pyramid: "))
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)
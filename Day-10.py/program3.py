#Question- Write a program to Print number pyramid
n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + str(i) * (2 * i - 1))
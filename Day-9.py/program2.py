#Question- Write a program to Print reverse number triangle
n = 5
for i in range(n, 0, -1):
    print(" " * (n - i) + str(i) * i)
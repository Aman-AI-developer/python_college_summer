#Question- Write a program to Print character pyramid.
n = 5
char = "A"
for i in range(1, n + 1):
    print(" " * (n - i) + char * (2 * i - 1))
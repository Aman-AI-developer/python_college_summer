#Question- Write a program to Print number triangle.
n = int(input("Enter the number of rows for the number triangle: "))
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
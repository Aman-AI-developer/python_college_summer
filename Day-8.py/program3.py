#Question- Q31	Write a program to Print character triangle.
#A
#AB
#ABC
#ABCD
#ABCDE
n = int(input("Enter the number of rows for the character triangle: "))
for i in range(1, n + 1):
    for j in range(65, 65 + i):
        print(chr(j), end="")
    print()

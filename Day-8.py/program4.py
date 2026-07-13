#Question- Write a program to Print repeated-number pattern.
#1
#22
#333
#4444
#55555
n = int(input("Enter the number of rows for the repeated-number pattern: "))
for i in range(1, n + 1):
    print(str(i) * i)


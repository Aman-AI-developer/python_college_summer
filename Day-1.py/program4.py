#Question- WAP to count the number of digits in a given number.
num = int(input("Enter a number to count its digits: "))
count = 0
while num > 0:
    num //= 10
    count += 1
print("The number of digits in the given number is:", count)
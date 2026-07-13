#Question- WAP to find the sum of the digits of a given number.
num = int(input("Enter a number to find the sum of its digits: "))
sum_of_digits = 0
while num > 0:
    sum_of_digits += num % 10
    num //= 10
print("The sum of the digits of the given number is:", sum_of_digits)
#Question- WAP to find product of the digits of a given number.
num = int(input("Enter a number to find the product of its digits: "))   
product = 1
while num > 0:
    product *= num % 10
    num //= 10
print("The product of the digits of the given number is:", product)
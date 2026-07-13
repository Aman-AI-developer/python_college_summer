#Question- WAP to find GCD of two numbers 
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Find the smaller number
if num1 < num2:
    smaller = num1
else:
    smaller = num2

# Find the GCD
for i in range(1, smaller + 1):
    if (num1 % i == 0) and (num2 % i == 0):
        gcd = i

print("The GCD of", num1, "and", num2, "is", gcd)
#Question- WAP to find LCM of two numbers
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Find the larger number
if num1 > num2:
    larger = num1
else:
    larger = num2

# Find the LCM
while True:
    if larger % num1 == 0 and larger % num2 == 0:
        lcm = larger
        break
    larger += 1

print("The LCM of", num1, "and", num2, "is", lcm)
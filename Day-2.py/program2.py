#Question- WAP to reverse a given number.
num = int(input("Enter a number to reverse it: "))
reverse = 0
while num > 0:
    reverse = reverse * 10 + num % 10
    num //= 10
print("The reversed number is:", reverse)
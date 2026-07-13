#Question- WAP to check whether a given number is palindrome or not.
num = int(input("Enter a number to check if it is a palindrome: "))
original_num = num
reverse = 0
while num > 0:
    reverse = reverse * 10 + num % 10
    num //= 10
if original_num == reverse:
    print("The given number is a palindrome.")
else:
    print("The given number is not a palindrome.")
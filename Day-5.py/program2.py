#Question- WAP to check strong number
import math
num = int(input("Enter a number: "))
num_str = str(num)
num_digits = len(num_str)
sum_of_factorials = sum(math.factorial(int(digit)) for digit in num_str)
if sum_of_factorials == num:
    print(num, "is a strong number")
else:
    print(num, "is not a strong number")
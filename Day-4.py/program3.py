#Question- WAP to print armstrong numbers in a given range
lower = int(input("Enter the lower range: "))
upper = int(input("Enter the upper range: "))

print(f"Armstrong numbers in the range [{lower}, {upper}]:")
for num in range(lower, upper + 1):
    num_str = str(num)
    num_digits = len(num_str)
    sum_of_powers = sum(int(digit) ** num_digits for digit in num_str)
    if sum_of_powers == num:
        print(num)
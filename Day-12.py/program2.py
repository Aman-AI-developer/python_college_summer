#Question- Write a program to Write function for Armstrong
def is_armstrong(num):
    # Convert the number to string to easily iterate over digits
    digits = str(num)
    num_digits = len(digits)
    
    # Calculate the sum of the digits raised to the power of num_digits
    sum_of_powers = sum(int(digit) ** num_digits for digit in digits)
    
    # Check if the sum of powers is equal to the original number
    return sum_of_powers == num

# Example usage
num = int(input("Enter a number: "))
if is_armstrong(num):
    print(num, "is an Armstrong number.")
else:
    print(num, "is not an Armstrong number.")
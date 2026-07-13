 #Question- WAP to convert decimal number to binary number
num = int(input("Enter a decimal number: "))
binary = bin(num)[2:]
print(f"The binary representation of {num} is: {binary}")
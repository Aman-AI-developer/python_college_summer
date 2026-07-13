#Question- WAP to find largest prime factor of a number
num = int(input("Enter a number: "))
largest_prime_factor = 1
i = 2
while i * i <= num:
    while num % i == 0:
        largest_prime_factor = i
        num //= i
    i += 1
if num > 1:
    largest_prime_factor = num
print(f"The largest prime factor of the given number is: {largest_prime_factor}")
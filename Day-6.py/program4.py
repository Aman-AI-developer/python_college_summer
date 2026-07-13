#Question- WAP to find x^y using recursion
def power(x, y):
    if y == 0:
        return 1
    else:
        return x * power(x, y - 1)

x = int(input("Enter the base (x): "))
y = int(input("Enter the exponent (y): "))
result = power(x, y)
print(f"{x}^{y} = {result}")
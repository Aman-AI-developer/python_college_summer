#Question- write a program to Rotate array left.
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

d = int(input("Enter the number of positions to rotate left: "))

print("The array is:", arr)
for _ in range(d):
    arr.append(arr.pop(0))
print("The rotated array is:", arr)
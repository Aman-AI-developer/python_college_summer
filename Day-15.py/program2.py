#Question- Write a program to Rotate array right.
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

d = int(input("Enter the number of positions to rotate right: "))

print("The array is:", arr)
for _ in range(d):
    arr.insert(0, arr.pop())
print("The rotated array is:", arr)
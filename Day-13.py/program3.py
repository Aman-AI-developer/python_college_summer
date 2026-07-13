#Question- Write a program to Find largest and smallest element
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

largest = max(arr)
smallest = min(arr)

print("The array is:", arr)
print("Largest element is:", largest)
print("Smallest element is:", smallest)
#Question- Write a program to Frequency of an element
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

target = int(input("Enter the element to find frequency of: "))
frequency = arr.count(target)

print("The array is:", arr)
print(f"Frequency of {target} is: {frequency}")
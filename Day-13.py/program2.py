#Question- Write a program to Find sum and average of array
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

total = sum(arr)
average = total / n if n > 0 else 0

print("The array is:", arr)
print("Sum of the array is:", total)
print("Average of the array is:", average)
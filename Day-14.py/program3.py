#Question- Write a program to Second largest element
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

if len(arr) < 2:
    print("Array should have at least two elements")
else:
    largest = max(arr)
    second_largest = float('-inf')
    for num in arr:
        if num != largest and num > second_largest:
            second_largest = num
    print("The array is:", arr)
    print("Second largest element is:", second_largest)
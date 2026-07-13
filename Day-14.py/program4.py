#Question- Write a program to Find duplicates in array
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

duplicates = []
for i in range(len(arr)):
    for j in range(i+1, len(arr)):
        if arr[i] == arr[j] and arr[i] not in duplicates:
            duplicates.append(arr[i])

if duplicates:
    print("The array is:", arr)
    print("Duplicates are:", duplicates)
else:
    print("The array is:", arr)
    print("No duplicates found.")
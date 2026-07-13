#Question- Write a program to Count even and odd elements
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

even_count = 0
odd_count = 0
for num in arr:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("The array is:", arr)
print("Number of even elements:", even_count)
print("Number of odd elements:", odd_count)
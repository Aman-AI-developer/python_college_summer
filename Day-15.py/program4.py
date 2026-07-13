#Question- Write a program to Move zeroes to end.
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

print("The array is:", arr)
zeroes = arr.count(0)
arr = [x for x in arr if x != 0]
arr.extend([0] * zeroes)
print("The array with zeroes at the end is:", arr)
#Question- Write a program to Reverse array
arr = []
n = int(input("Enter the number of elements in the array: "))
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

print("The array is:", arr)
arr.reverse()
print("The reversed array is:", arr)
#Question- Write a program to Remove duplicates from array
def remove_duplicates(arr):
    return list(set(arr))
#example usage
arr = [1, 2, 3, 2, 4, 1, 5]
result = remove_duplicates(arr)
print(result)
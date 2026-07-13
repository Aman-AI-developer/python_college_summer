#Question- Write a program to Union of arrays
def union_of_arrays(arr1, arr2):
    return list(set(arr1) | set(arr2))

# Example usage
arr1 = [1, 2, 3]
arr2 = [3, 4, 5]
union = union_of_arrays(arr1, arr2)
print(union)
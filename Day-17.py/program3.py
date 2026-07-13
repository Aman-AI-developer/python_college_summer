#Question- Write a program to Intersection of arrays
def intersection_of_arrays(arr1, arr2):
    return list(set(arr1) & set(arr2))

# Example usage
arr1 = [1, 2, 3]
arr2 = [3, 4, 5]
intersection = intersection_of_arrays(arr1, arr2)
print(intersection)
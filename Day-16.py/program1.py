#Question- Write a program to Find missing number in array
def find_missing_number(arr, n):
    # Calculate the expected sum of first n natural numbers
    expected_sum = n * (n + 1) // 2
    
    # Calculate the actual sum of the array elements
    actual_sum = sum(arr)
    
    # The missing number is the difference between expected and actual sum
    missing_number = expected_sum - actual_sum
    
    return missing_number
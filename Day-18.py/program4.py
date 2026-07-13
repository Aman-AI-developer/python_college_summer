#Question- Write a program to Sort array in descending order
def sort_descending(arr):
    arr.sort(reverse=True)
    return arr

# Example usage
if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", numbers)
    sorted_numbers = sort_descending(numbers)
    print("Array sorted in descending order:", sorted_numbers)
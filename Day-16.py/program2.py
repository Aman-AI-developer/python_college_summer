#Question- Write a program to Find maximum frequency element.
def find_max_frequency_element(arr):
    frequency = {}
    for num in arr:
        frequency[num] = frequency.get(num, 0) + 1

    max_frequency = 0
    max_element = None
    for element, freq in frequency.items():
        if freq > max_frequency:
            max_frequency = freq
            max_element = element

    return max_element, max_frequency
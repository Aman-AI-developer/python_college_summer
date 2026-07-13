#Question- Write a program to Find common characters in strings
def find_common_characters(str1, str2):
    set1 = set(str1)
    set2 = set(str2)
    common = set1.intersection(set2)
    return ''.join(common)

# Test the function
str1 = "hello"
str2 = "world"
print(find_common_characters(str1, str2))  # Output: "lo"
#Question- Write a program to Remove duplicate characters
def remove_duplicates(s):
    seen = set()
    result = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return ''.join(result)

# Test the function
s = "programming"
print(remove_duplicates(s))  # Output: "progamin"
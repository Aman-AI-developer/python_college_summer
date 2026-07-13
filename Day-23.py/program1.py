#Question- Write a program to Find first non-repeating character
def first_non_repeating_char(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    for char in s:
        if freq[char] == 1:
            return char
    return None

# Example usage
if __name__ == "__main__":
    string = "hello"
    print(f"String: {string}")
    print(f"First non-repeating character: {first_non_repeating_char(string)}")
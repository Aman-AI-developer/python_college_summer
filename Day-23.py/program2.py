#Question- Write a program to Find first repeating character.
def first_repeating_char(s):
    seen = set()
    for char in s:
        if char in seen:
            return char
        seen.add(char)
    return None

# Example usage
if __name__ == "__main__":
    string = "hello"
    print(f"String: {string}")
    print(f"First repeating character: {first_repeating_char(string)}")
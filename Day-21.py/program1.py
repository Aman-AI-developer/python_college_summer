#Question- Write a program to Find string length without strlen().
def find_string_length(s):
    length = 0
    for char in s:
        length += 1
    return length

# Example usage
if __name__ == "__main__":
    string = "Hello, World!"
    print(f"String: {string}")
    print(f"Length of the string: {find_string_length(string)}")
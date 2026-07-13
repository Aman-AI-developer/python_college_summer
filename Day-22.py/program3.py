#Question- Write a program to Character frequency
def character_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq

# Example usage
if __name__ == "__main__":
    string = "Hello, World!"
    print(f"String: {string}")
    print(f"Character frequency: {character_frequency(string)}")
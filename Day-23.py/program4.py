#Question- Write a program to Find maximum occurring character
def max_occurring_char(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return max(freq, key=freq.get)

# Example usage
if __name__ == "__main__":
    string = "hello"
    print(f"String: {string}")
    print(f"Maximum occurring character: {max_occurring_char(string)}")
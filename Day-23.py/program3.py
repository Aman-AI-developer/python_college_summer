#Question- Write a program to Check anagram strings.
def are_anagrams(s1, s2):
    # Remove spaces and convert to lowercase
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    
    # If lengths are different, they can't be anagrams
    if len(s1) != len(s2):
        return False
    
    # Count character frequencies
    freq1 = {}
    freq2 = {}
    
    for char in s1:
        freq1[char] = freq1.get(char, 0) + 1
    
    for char in s2:
        freq2[char] = freq2.get(char, 0) + 1
    
    # Compare frequency dictionaries
    return freq1 == freq2

# Example usage
if __name__ == "__main__":
    string1 = "listen"
    string2 = "silent"
    print(f"String 1: {string1}")
    print(f"String 2: {string2}")
    print(f"Are anagrams: {are_anagrams(string1, string2)}")
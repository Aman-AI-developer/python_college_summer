#Question- Write a program to Count vowels and consonants.
def count_vowels_and_consonants(s):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for char in s:
        if char.isalpha():  # Check if the character is a letter
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count

# Example usage
if __name__ == "__main__":
    string = "Hello, World!"
    print(f"String: {string}")
    vowels, consonants = count_vowels_and_consonants(string)
    print(f"Number of vowels: {vowels}")
    print(f"Number of consonants: {consonants}")
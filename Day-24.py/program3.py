#Question- Write a program to Find longest word
def find_longest_word(words):
    longest_word = ""
    for word in words:
        if len(word) > len(longest_word):
            longest_word = word
    return longest_word

# Test the function
word_list = ["apple", "banana", "cherry", "date"]
print(find_longest_word(word_list))  # Output: "banana"
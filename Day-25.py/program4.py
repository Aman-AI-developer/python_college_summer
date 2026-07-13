#Question- Write a program to Sort words by length
def sort_words_by_length(words):
    return sorted(words, key=len)

# Test the function
word_list = ["apple", "banana", "cherry", "date"]
print(sort_words_by_length(word_list))  # Output: ["date", "apple", "cherry", "banana"]
#Question- Write a program to Compress a string
def compress_string(s):
    if not s:
        return s
    compressed = []
    current_char = s[0]
    count = 1
    for i in range(1, len(s)):
        if s[i] == current_char:
            count += 1
        else:
            compressed.append(current_char + str(count))
            current_char = s[i]
            count = 1
    compressed.append(current_char + str(count))
    return ''.join(compressed)

# Test the function
s = "aaabbbcccaaa"
print(compress_string(s))  # Output: a3b3c3a3
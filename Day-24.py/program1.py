#Question- Write a program to Check string rotation
def is_rotation(s1, s2):
    if len(s1) != len(s2):
        return False
    s1s1 = s1 + s1
    return s2 in s1s1

# Test the function
s1 = "abcde"
s2 = "cdeab"
print(is_rotation(s1, s2))  # Output: True
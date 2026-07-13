#Question- Write a program to Check palindrome string
def is_palindrome(s):
    # Remove non-alphanumeric characters and convert to lowercase
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    # Check if the cleaned string is equal to its reverse
    return cleaned == cleaned[::-1]

# Example usage
if __name__ == "__main__":
    string = "A man, a plan, a canal, Panama"
    print(f"String: {string}")
    print(f"Is palindrome: {is_palindrome(string)}")
#Question- Write a program to Create voting eligibility system
def check_voting_eligibility(age):
    if age >= 18:
        return "Eligible to vote"
    else:
        return "Not eligible to vote"

# Test the function
print(check_voting_eligibility(20))  # Output: "Eligible to vote"
print(check_voting_eligibility(16))  # Output: "Not eligible to vote"
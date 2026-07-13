#Question- Write a program to Create ATM simulation
class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return self.balance
        else:
            return "Insufficient funds"

    def check_balance(self):
        return self.balance

# Test the ATM class
atm = ATM(1000)
print(atm.check_balance())  # Output: 1000
print(atm.deposit(500))     # Output: 1500
print(atm.withdraw(200))    # Output: 1300
print(atm.withdraw(2000))   # Output: "Insufficient funds"
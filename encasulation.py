# Encapsulation - hiding internal details

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        """Add money to account"""
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}")
        else:
            print("Deposit amount must be positive")
    
    def withdraw(self, amount):
        """Take money from account"""
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew ${amount}")
        else:
            print("Insufficient funds")
    
    def get_balance(self):
        """Check current balance"""
        return self.balance

# Create object and test
account = BankAccount(owner="Alice", balance=250)
account.deposit(100)
account.withdraw(50)
print("Final Balance:", account.get_balance())
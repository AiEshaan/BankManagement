from bank_account import BankAccount

class Bank:
    def __init__(self):
        self.accounts = []
        
    def add_account(self, account):
        self.accounts.append(account)
        print(f"{account.name}'s account added successfully.")
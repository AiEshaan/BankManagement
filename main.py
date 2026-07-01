from bank_account import BankAccount

# Creating objects
acc1 = BankAccount("Eshaan", 12345, 1000)
acc2 = BankAccount("Ishta", 10002, 5000)
acc3 = BankAccount("Rahul", 10003, 2500)

# Invalid balance
acc4 = BankAccount("ABC", 11111, -5000)

print()

# Printing objects (__str__)
print(acc1)
print(acc2)
print(acc3)
print(acc4)

print()

# Deposit
acc1.deposit(500)

print()

# Invalid Deposit
acc1.deposit(-500)

print()

# Withdraw
acc1.withdraw(300)

print()

# Invalid Withdraw
acc1.withdraw(10000)

print()

# Static Method
print("Valid Account Number:",
      BankAccount.is_valid_account_number(12345))

print("Valid Account Number:",
      BankAccount.is_valid_account_number(123))

print()

# Class Method
acc5 = BankAccount.from_string("Virat,55555,8000")

print(acc5)

print("Learning Git with ChatGPT 🚀")
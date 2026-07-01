class BankAccount:

    # Constructor
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number

        if balance >= 0:
            self.__balance = balance
        else:
            self.__balance = 0
            print("Invalid opening balance. Account created with ₹0.")

    # Property (Getter)
    @property
    def balance(self):
        return self.__balance

    # Deposit Method
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
        else:
            self.__balance += amount
            print(f"₹{amount} deposited successfully.")
            print(f"Current Balance: ₹{self.balance}")

    # Withdraw Method
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.__balance:
            print(f"Insufficient balance. Available Balance: ₹{self.balance}")
        else:
            self.__balance -= amount
            print(f"₹{amount} withdrawn successfully.")
            print(f"Current Balance: ₹{self.balance}")

    # Static Method
    @staticmethod
    def is_valid_account_number(account_number):
        return len(str(account_number)) == 5

    # Class Method
    @classmethod
    def from_string(cls, data):
        name, account_number, balance = data.split(",")

        return cls(
            name,
            int(account_number),
            float(balance)
        )

    # Magic Method
    def __str__(self):
        return (
            f"Account Holder : {self.name}\n"
            f"Account Number : {self.account_number}\n"
            f"Balance        : ₹{self.balance}\n"
            + "-" * 30
        )
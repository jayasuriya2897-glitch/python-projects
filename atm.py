class ATM:
    def __init__(self, name, pin, balance):
        self.name = name
        self.pin = pin
        self.balance = balance

    # PIN Verification
    def verify_pin(self, entered_pin):
        if entered_pin == self.pin:
            print("PIN Verified Successfully")
        else:
            print("Invalid PIN")

    # Check Balance
    def check_balance(self):
        print("Available Balance:", self.balance)

    # Deposit
    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposit Successful")
        print("Available Balance:", self.balance)

    # Withdraw
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawal Successful")
            print("Available Balance:", self.balance)
        else:
            print("Insufficient Balance")


# Object Creation
atm1 = ATM("Suriya", 1234, 10000)

# Method Calls
atm1.verify_pin(1234)
atm1.check_balance()
atm1.deposit(2000)
atm1.withdraw(3000)

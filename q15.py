class InsufficientFundsError(Exception):
    pass

class InvalidTransactionError(Exception):
    pass

class AccountRestrictionError(Exception):
    pass

class BankAccount:
    def __init__(self, acc_no, name, balance, status="Active"):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.status = status  

    def deposit(self, amount):
        if self.status != "Active":
            raise AccountRestrictionError(f"Cannot deposit. Account of {self.name} is {self.status}.")
        if amount <= 0:
            raise InvalidTransactionError("Deposit amount must be greater than zero.")
        self.balance += amount
        print(f"Rs. {amount} deposited to {self.name}'s account. Balance: Rs. {self.balance}")

    def withdraw(self, amount):
        if self.status != "Active":
            raise AccountRestrictionError(f"Cannot withdraw. Account of {self.name} is {self.status}.")
        if amount <= 0:
            raise InvalidTransactionError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise InsufficientFundsError(f"Failed! Rs. {amount} requested, but balance is only Rs. {self.balance}.")
        self.balance -= amount
        print(f"Rs. {amount} withdrawn by {self.name}. Balance: Rs. {self.balance}")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    print("--- banking exception handling ---")
    acc1 = BankAccount("SBI001", "Rahul Sharma", 5000, "Active")
    acc2 = BankAccount("HDFC002", "Priya Verma", 10000, "Frozen")
    print("\nScenario 1: Normal Withdrawal")
    try:
        acc1.withdraw(2000)
    except Exception as e:
        print(f"Error: {e}")
    print("\nScenario 2: Insufficient Funds")
    try:
        acc1.withdraw(6000) 
    except InsufficientFundsError as e:
        print(f"InsufficientFundsError: {e}")
    print("\nScenario 3: Invalid Transaction")
    try:
        acc1.deposit(-500) 
    except InvalidTransactionError as e:
        print(f"InvalidTransactionError: {e}")
    
    print("\nScenario 4: Account Restriction")
    try:
        acc2.withdraw(1000) 
    except AccountRestrictionError as e:
        print(f"AccountRestrictionError: {e}")
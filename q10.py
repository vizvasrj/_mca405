class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Rs. {amount} deposited to {self.name}'s account. Balance: Rs. {self.balance}")

    def withdraw(self, amount):
        pass

    def calculate_interest(self):
        pass

class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        if self.balance - amount >= 500:
            self.balance -= amount
            print(f"Savings withdrawal of Rs. {amount} successful. Balance: Rs. {self.balance}")
        else:
            print(f"Savings withdrawal failed for {self.name}! Minimum balance of Rs. 500 required.")

    def calculate_interest(self):
        interest = self.balance * 0.04  
        print(f"Savings Interest for {self.name}: Rs. {interest}")

class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        if self.balance + 10000 >= amount:
            self.balance -= amount
            print(f"Current withdrawal of Rs. {amount} successful. Balance: Rs. {self.balance}")
        else:
            print(f"Current withdrawal failed for {self.name}! Overdraft limit exceeded.")

    def calculate_interest(self):
        print(f"Current Account of {self.name} earns NO interest.")

class FixedDepositAccount(BankAccount):
    def withdraw(self, amount):
        self.balance -= (amount + 200)
        print(f"FD withdrawal of Rs. {amount} successful (Rs. 200 penalty applied). Balance: Rs. {self.balance}")

    def calculate_interest(self):
        interest = self.balance * 0.07  
        print(f"FD Interest for {self.name}: Rs. {interest}")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    print("--- BANKING SYSTEM ---")
    acc1 = SavingsAccount("SBI001", "Rahul Sharma", 2000)
    acc2 = CurrentAccount("HDFC002", "Priya Patel", 5000)
    acc3 = FixedDepositAccount("PNB003", "Amit Singh", 10000)
    accounts = [acc1, acc2, acc3]
    print("\n--- WITHDRAWAL OPERATIONS ---")
    for acc in accounts:
        acc.withdraw(3000) 
    print("\n--- INTEREST CALCULATION ---")
    for acc in accounts:
        acc.calculate_interest()
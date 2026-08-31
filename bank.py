class BankAccount:
    
    def __init__(self, name, balance=0.0):
        self.name = name         
        self.balance = balance    
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Successfully deposited ${amount:.2f}")
        else:
            print("Error: Deposit amount must be greater than zero.")

   
    def withdraw(self, amount):
        if amount <= 0:
            print("Error: Withdrawal amount must be greater than zero.")
        elif amount > self.balance:
            print(f"Error: Insufficient funds! Your balance is ${self.balance:.2f}")
        else:
            self.balance -= amount
            print(f"Successfully withdrew ${amount:.2f}")

    
    def display_details(self):
        print("\n--- Account Details ---")
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: ${self.balance:.2f}")
        print("-----------------------")



if __name__ == "__main__":
    
    account = BankAccount("John Doe", 500.0)

   
    account.display_details()

    
    account.deposit(150.0)
    
    
    account.withdraw(100.0)
    
   
    account.withdraw(600.0)

    
    account.display_details()

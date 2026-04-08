class BankAccount:
    def withdraw(self, amount):
        print("Withdraw:", amount)
        
        
class SavingAccount(BankAccount):
    def __init__(self, balance):
        self.balance = balance
        
    def withdraw(self, amount):
        if self.balance - amount < 1000:
            print("Minimum balance required")
        else:
            self.balance -= amount
            print("Withdraw successful")
            
s = SavingAccount(5000)
s.withdraw(4500)    
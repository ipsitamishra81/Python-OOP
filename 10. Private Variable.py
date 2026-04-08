class Account:
    def __init__(self):
        self.__balance = 0
        
    def deposit(self, amount):
        self.__balance += amount
        
    def withdraw(self, amount):
        self.__balance -= amount
        
    def show(self):
        print(self.__balance)
        
a = Account()
a.deposit(1000)
a.withdraw(200)
a.show()
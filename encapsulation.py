class BankAccount:
    def __init__(self,__balance):
        self.__balance=__balance

    def deposit(self,amount):
        self.amount=amount
        self.__balance=self.__balance + self.amount
    
    def withdraw(self,amount):
        if self.__balance>=self.amount:
            self.amount=amount
            self.__balance=self.__balance - self.amount
    def get_balance(self):
        print(self.__balance)

b=BankAccount(1000)
b.deposit(500)
b.withdraw(300)
b.get_balance()
class account:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    def deposit(self,amount):
        if amount>self.__balance:
             self.__balance+=amount
    def withdraw(self,amount):
         if amount<self.__balance:
             self.__balance-=amount
    def getter_balance(self):
        return self.__balance
    def getter_name(self):
        return self.name
    
p = account("kirthi",1000)
p.deposit(500)
p.withdraw(100)
print(p.getter_balance())
print(p.getter_name())
        
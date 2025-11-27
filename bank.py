class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited:${amount}")
        else:
            print("invalid") 

    def withdraw (self,amount) :
        if 0<amount <=self.__balance:
            self.__balance -=amount
            print(f"withdraw:${amount}") 
        else :
            print ("error!!") 

    def get_balance(self) :
        return self.__balance 

account=BankAccount(3000) 
print("CURRENT BALANCE:",account.get_balance())
account.deposit(4500) 
account.withdraw(200)
print("CURRENT BALANCE:",account.get_balance())
print (account.__balance)
           

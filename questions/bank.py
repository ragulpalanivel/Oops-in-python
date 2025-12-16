class BankAccount():
    def __init__(self,name,balance=0):
        self.name=name
        self.balance=balance
    
    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f"Deposited { amount}")
        
    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient Balance")
        else:
            self.balance=self.balance - amount
    
    def __str__(self):
        return f"Account Holder Name : {self.name} \n Account Balance : {self.balance}"

A=BankAccount("Ragul",1000)
print(A)
A.deposit(200)
A.withdraw(500)
print(A)
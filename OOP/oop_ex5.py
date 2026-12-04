# Exercise 5: Bank account with history
# Make a BankAccount with a private balance and a private history list. deposit() must
# refuse 0 or less, withdraw() must refuse more than the balance, and both must save a
# line in the history. Add get_balance() and show_history() .

class BankAccount:
    def __init__(self ,balance=0):
        self.__balance = balance
        self.__history = []
    def deposit(self ,amount):
        if amount<=0:
            print("Invalid Amount")
        else:
            self.__balance = self.__balance+amount
            print(f"after depositing Rs. {amount} Your current balance is {self.__balance}")
            self.add_history(f"Deposit Rs .{amount} and Balance Rs. {self.__balance}")
            
    def withdraw(self ,amount):
        if amount>self.__balance or amount<=0:
            print("Invalid Amount")
        else:
            self.__balance = self.__balance-amount
            print(f"Withdraw amount is Rs. {amount} and your Remaining balance is {self.__balance}")
            self.add_history(f"Withdraw Rs .{amount} and Balance Rs. {self.__balance}")

    def add_history(self ,text):
        self.__history.append(text)

    def get_balance(self):
        return self.__balance

    def show_history(self):
        for i in self.__history:
            print(i)

amount1 = BankAccount(5000)
amount1.deposit(4000)
amount1.withdraw(2000)
print(amount1.get_balance())
amount1.show_history()
    
        
    


            
        
    
    
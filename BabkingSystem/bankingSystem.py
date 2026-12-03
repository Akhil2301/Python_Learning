class BankAccount:
    def __init__(self):
        self.balance=0
        print("Welcome to the machine");
    def deposit(self):
        amount=float(input("Enter the amount to be deposited: "))
        self.balance+=amount
        print("\nAmount deposited: ",amount)
    def withdraw(self):
        amount=float(input("Enter amount to be withdrawn : "))
        if self.balance>=amount:
            self.balance-=amount;
            print("\nYou Withdrew : ",amount)
        else:
            print("\nInsufficient balance")
    def displayBalance(self):
        print("Net available balance =",self.balance)


account=BankAccount();
account.deposit();
account.withdraw();
account.displayBalance();
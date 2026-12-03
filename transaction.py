balance=10000;
amount=int(input("Enter withdrawl amount:: "));

if(amount<=0):
    print("Invalid withdrawl amount");
elif amount>balance:
    print("insufficient balance");
elif amount%100!=0:
    print("Enter amount in multiple of 100");
else:
    balance=balance-amount;
    print("Withdrawl success!");
    print("remaining balance",balance)
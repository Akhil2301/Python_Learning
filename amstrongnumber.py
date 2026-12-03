num=int(input("Enter a number:"));
orginal=num;
power=len(str(num));
total=0;
while(num>0):
    digit=num%10;
    total+=digit**power;
    num//=10;
if total==orginal:
    print("armstrong number");
else:
    print("not an armstrong number")
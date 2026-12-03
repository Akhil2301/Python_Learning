try:
    n=1;
    res=100/n;
except ZeroDivisionError:
    print("can't divide by zero")
except ValueError:
    print("Enter a valid number")
else:
    print("result is ",res)   
finally:
    print("Execution Complete")
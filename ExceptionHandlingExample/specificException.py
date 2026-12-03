try:
    x=int('str')
    inv=1/x
except ValueError:
    print("not valid!")
except ZeroDivisionError:
    print("zero has no inverse")
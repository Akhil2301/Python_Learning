a=["10","twenty",30]
try:
    total=int(a[0])+int(a[1])
except (ValueError,TypeError) as e:
    print("error",e);
except IndexError:
     print("Index out of range")    
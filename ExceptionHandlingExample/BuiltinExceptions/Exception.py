try:
    raise Exception("This is a generic exception")
except Exception as e:
    print(e)
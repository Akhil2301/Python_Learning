try:
    li = [1] * (10**10)
except MemoryError as e:
    print(e)
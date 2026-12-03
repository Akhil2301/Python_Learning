try:
    raise ArithmeticError("Arithmetic error occurred")
except ArithmeticError as e:
    print(e)
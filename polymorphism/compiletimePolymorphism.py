class Claculator:
    def add(self,*numbers):
        return sum(numbers)
calc=Claculator()

print(calc.add(5))
print(calc.add(5,10))
print(calc.add(5,10,15))

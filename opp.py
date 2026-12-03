class Dog:
    species='Canine'

    def __init__(self,name,age):
        self.name=name
        self.age=age

dog1=Dog('buddy',3)
print(dog1.name)
print(dog1.species)
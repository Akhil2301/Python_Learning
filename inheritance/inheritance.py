class Animal:
    def __init__(self,name):
        self.name=name
    def info(self):
        print("Animal Name : ",self.name)

class Dog(Animal):
    def Sound(self):
        print(self.name,"barks")

d=Dog("Buddy")
d.info()
d.Sound()
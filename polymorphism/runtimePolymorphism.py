class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meow")

animals=[Dog(),Cat(),Animal()]

for animal in animals:
    animal.sound()
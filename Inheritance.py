# single
class Animal:
    def eat(self):
        print("Animals eat")

class Dog(Animal):
    def bark(self):
        print("dogs bark")

d = Dog()
d.eat()
d.bark()                
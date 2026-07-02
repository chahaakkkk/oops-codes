class Animal:
    def __init__(self,name):
        self.name=name
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def bark(self):
        print("Dog is Barking")

d=Dog("Tommy")
d.eat()
d.bark()
print(d.name)
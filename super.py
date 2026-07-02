class Person:
    def __init__(self,name):
        self.name=name
class Student(Person):
    def __init__(self,name,roll_no):
        super().__init__(name)
        self.roll_no=roll_no

    def display(self):
        print("Name: ",self.name)
        print("Roll number: ",self.roll_no)

s=Student("Chahak",101)
s.display()

p=Person("Kanak")
print(p.name)

s.display()
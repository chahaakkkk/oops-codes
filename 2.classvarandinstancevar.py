class Student:
    college="OIST"
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print("College: ",self.college)
        print("Name: ",self.name)
        print("Age: ",self.age)

s1=Student("Chahak",21)
s1.display()
s2=Student("Kanak",19)
s2.display()
Student.college="IIT Delhi"
s1.display()
s2.display()
s1.college="MANIT"
s1.display()
class Student:
    college="OIST"

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print("College: ",self.college)
        print("Name: ",self.name)
        print("Age: ",self.age)

    @classmethod
    def change_college(self,new_college):
        self.college=new_college

s1=Student("Chahak",21)
s1.display()
s2=Student("Kanak",19)
s2.display()
Student.change_college("MANIT")
s1.display()
s2.display()
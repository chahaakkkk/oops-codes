class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("Name: ",self.name)
        print("Age: ",self.age)
    @staticmethod
    def is_vaild_age(age):
        if age>=18:
            return True
        else:
            return False
        
s1=Student("Chahak",21)
s1.display()
print(Student.is_vaild_age(21))
print(Student.is_vaild_age(15))
class Employee:
    company="Google"#class variable
    def __init__(self,name):
        self.name=name
e=Employee("chahak")#instance variable
print(e.company,e.name)

#changing company name

e.company="Meta" #wrong
print(e.company)

Employee.company="Meta"
print(e.company,e.name)
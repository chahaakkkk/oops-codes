class ComplexNumber:
    def __init__(self,real,imag):
        self.real=real
        self.imag=imag

    def __add__(self,other):
        return ComplexNumber(self.real+other.real,self.imag+other.imag)
    
    def show(self):
        print(self.real,"+",self.imag, "i")

c1=ComplexNumber(1,2)
c2=ComplexNumber(2,3)
c3=c1+c2
c3.show()
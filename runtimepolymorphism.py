class Shape:
    def area(self):
        print("Calculating Area")

class Circle(Shape):
    def area(self):
        print("Area of Circle")

class Rectange(Shape):
    def area(self):
        print("Area of Rectange")

c=Circle()
r=Rectange()
c.area()
r.area()
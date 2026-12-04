# Exercise 2: Rectangle calculator
# Make a class Rectangle with length and width . Add three methods: area() ,
# perimeter() and is_square() (True when both sides are equal). Test it with a 10 × 4 and
# a 5 × 5 rectangle.

class Rectangle:
    def __init__(self ,length ,width):
        self.length = float(length)
        self.width = float(width)
    def area(self):
        area = self.length * self.width
        print(f"area is {area}")
    def parimeter(self):
        parimeter = 2*(self.length + self.width)
        print(f"parameter is {parimeter}")
    def is_square(self):
        if self.length == self.width:
            print(True)
        else:
            print(False)

rectangle1 = Rectangle(10 ,4)
rectangle1.area()
rectangle1.parimeter()
rectangle1.is_square()
rectangle2 = Rectangle(5 ,5)
rectangle2.area()
rectangle2.parimeter()
rectangle2.is_square()
# Exercise 1: Mobile phone class
# Make a class Mobile with brand , model and price . Add a method show() that prints
# the phone like Samsung A15: Rs. 45000 . Make 3 objects and call show() on each.

class Mobile:
    def __init__(self ,brand ,model ,price):
        self.brand = brand
        self.model = model
        self.price = price
    def show(self):
            print(f"{self.brand} {self.model}: Rs. {self.price}")

Mobile1 = Mobile("realme" ,"5" , 34000)
Mobile2 = Mobile("tecno" ,"20" ,  50000)
Mobile3 = Mobile("vivo" ,"10" , 60000)
Mobile1.show()
Mobile2.show()
Mobile3.show()



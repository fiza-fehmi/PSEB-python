# Exercise 4: Count the objects
# Make a class Student that counts how many students have been created. Every time a
# new object is made, the count goes up by 1. Make 3 students and print the count.

class Student:
    count = 0
    def __init__(self ,name ,department):
        self.name = name
        self.department = department
        Student.count = Student.count+1

std1 = Student("Amna" ,"Cs")
std2 = Student("Fiza" ,"IT")
std3 = Student("Akasha" ,"BBA")

print(f"student count is {Student.count}")

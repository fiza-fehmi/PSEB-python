# Exercise 3: Student report
# Make a class Student with a name and a list of marks . Add average() , grade() (A: 80+,
# B: 70+, C: 60+, else F) and report() . grade() must use average() , and report() must
# use both.

class Student:
    def __init__(self ,name ,marks):
        self.name = name
        self.marks = marks
    def average(self):
        total = sum(self.marks)
        average = total/len(self.marks)
        return average
    def grade(self):
        average = self.average()
        if average>80:
            return "A"
        elif average>70:
            return "B"
        elif average>60:
            return "C"
        else:
            return "F"
    def report(self):
        print(self.name ,self.grade() ,self.average())

student1 = Student("Ali" ,[67,54 ,32 ,89 ,77])
print(student1.average())
print(student1.grade())
student1.report()
    
# Exercise 9: Shapes with an abstract class
# Make an abstract class Shape with an abstract method area() and a normal method
# describe() . Make Circle , Rectangle and Triangle . Put one of each in a list, call
# describe() on each in a loop, and print the total area

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
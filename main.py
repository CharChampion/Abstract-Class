# Write a program to create a base class that consists of two functions 
# - one to display a value, and another function is an abstract method.
# Next, create a subclass that consists of a method similar to the abstract method.
# Finally, showcase how Abstraction is being implemented in this example.

from abc import ABC, abstractmethod
class Base(ABC):
    def __init__(self, name, color):
        self.name = name
        self.color = color
    @abstractmethod
    def display(self):
        pass

class Actual(Base):
    def __init__(self, name, color, age):
        self.age = age
        super().__init__(name, color)
    def display(self):
        print(f"My name is {self.name}. My favoriote color is {self.color}. My age is {self.age}.")

obj = Actual("Charvik", "Blue", 14)
obj.display()
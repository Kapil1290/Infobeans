from abc import ABC, abstractmethod
import time

class Shape(ABC):
    def __init__(self,length=0,breadth=0):
        self.length = length
        self.breadth = breadth

    @abstractmethod
    def draw(self):
        pass

    def get_breadth(self):
        return self.breadth

    def get_length(self):
        return self.length
    
    @abstractmethod
    def area(self):
        pass

    
class Circle(Shape):
    def __init__(self,radius):
        self.__radius = radius

    def area(self):
        print(f"Area of Circle : {3.14*self.__radius*self.__radius:.2f}")

    def draw(self):
        print("Circle is drawing.")
        time.sleep(1)
        print("Circle is drawing..")
        time.sleep(1)
        print("Circle is drawing...")
        time.sleep(1)
        print("done")
    

class Rectangle(Shape):
    def __init__(self,width,length):
        super().__init__(length)
        self.width = width

    def area(self):
        print(f"Area of Rectangle : {self.width*super().get_length()}")

    def draw(self):
        print("Rectangle is drawing")

class Triangle(Shape):
    def __init__(self,breadth,height):
        super().__init__(0,breadth)
        self.height = height

    def area(self):
        print(f"Area of Triangle : {1/2*(super().get_breadth()*self.height)}")

    def draw(self):
        print("Triangle is drawing")

t = Circle(12)
t.area()
t.draw()
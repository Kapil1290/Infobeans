from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self,name,id,salary,age):
        self.__name = name
        self.__id = id
        self.__salary = salary
        self.__age = age

    def get_amt(self):
        return self.__salary

    def set_amt(self,new_salary):
        self.__salary = new_salary


    @abstractmethod
    def calc_bonus():
        pass
    
    @abstractmethod
    def display_details(self):
        pass

class Developer(Employee):
    def __init__(self,name,id,salary,age):
        super().__init__(name,id,salary,age)
        
    def calc_bonus(self):
        amt = (20/100)*super().get_amt()
        super().set_amt(super().get_amt()-amt)
        print("bonus applied...")

    def display_details(self):
        print(super().get_amt())
        

class Manager(Employee):
    def __init__(self,name,id,salary,age):
        super().__init__(name,id,salary,age)
        
    def calc_bonus():
        amt = (20/100)*super().salary
        self.salary = self.salary-amt
        print("bonus applied...")

    def display_details(self):
        pass



class Intern(Employee):
    def __init__(self,name,id,salary,age):
        super().__init__(name,id,salary,age)
        
    def calc_bonus():
        amt = (20/100)*super().salary
        self.salary = self.salary-amt
        print("bonus applied...")

    def display_details(self):
        pass

d = Developer("kapil",101,12000,22)
d.calc_bonus()
d.display_details()
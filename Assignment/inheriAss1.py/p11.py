class Person:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age
    
    def get_name(self):
        return self.__name
    def get_age(self):
        return self.__age
    def display(self):
        return f"{self.__name}\n{self.__age}"

class Employee(Person):
    def __init__(self,name,age,id):
        super().__init__(name,age)
        self.__id = id
    def display(self):
        return f"{super().get_name()}\n{super().get_age()}\n{self.__id}"

class Manager(Employee):
    def __init__(self,name,age,id,team_members):
        super().__init__(name,age,id)
        self.__members = team_members
    def display(self):
        return f"{super().get_name()}\n{super().get_age()}\n{self.__id}"

m = Employee("kapil",22,100)
print(Manager.mro())
print(m.display())


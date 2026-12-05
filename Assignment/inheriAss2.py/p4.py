from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self,vehicle_number, owner, hours):
        self.__vehicle_number = vehicle_number
        self.__owner = owner
        self.__hour = hours

    def get_hour(self):
        return self.__hour

    def get_number(self):
        return self.__vehicle_number

    @abstractmethod
    def get_amt(self):
        pass

class Bike(Vehicle):
    def __init__(self,vehicle_number,owner,hour):
        super().__init__(vehicle_number,owner,hour)
    
    def get_amt(self):
        print(f"Your Vehicle Number : {super().get_number()}\nPrice : {super().get_hour()*10}")


class Car(Vehicle):
    def __init__(self,vehicle_number,owner,hour):
        super().__init__(vehicle_number,owner,hour)
    
    def get_amt(self):
        print(f"Your Vehicle Number : {super().get_number()}\nPrice : {super().get_hour()*30}")

class Bus(Vehicle):
    def __init__(self,vehicle_number,owner,hour):
        super().__init__(vehicle_number,owner,hour)
    
    def get_amt(self):
        print(f"Your Vehicle Number : {super().get_number()}\nPrice : {super().get_hour()*50}")

c = Car("MP091200","kapil",12)
c.get_amt()
from abc import ABC, abstractmethod
class Ride(ABC):
    def __init__(self,name,ride_km,source,destination):
        self.__name = name
        self.__ride_km = ride_km
        self.__source = source
        self.__destination = destination

    @abstractmethod
    def calc_amt(self):
        pass
    
    def get_kms(self):
        return self.__ride_km



class MiniRide(Ride):
    def __init__(self,name,ride_km,source,destination):
        super().__init__(name,ride_km,source,destination)
    def calc_amt(self):
        print(f"Total price : {super().get_kms()*10}")


class SedanRide(Ride):
    def __init__(self,name,ride_km,source,destination):
        super().__init__(name,ride_km,source,destination)
    def calc_amt(self):
        print(f"Total price : {super().get_kms()*15}")

class SUVRide(Ride):
    def __init__(self,name,ride_km,source,destination):
        super().__init__(name,ride_km,source,destination)
    def calc_amt(self):
        print(f"Total price : {super().get_kms()*20}")

s = SUVRide("kapil",12,"indore","dewas")
s.calc_amt()

from abc import ABC, abstractmethod
class Delivery(ABC):
    def __init__(self,name,source,destination):
        self.name = name
        self.source = source
        self.destination = destination

class BikeDelivery(Delivery):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)

    def get_price(self,distance):
        print(f"Distance is : {distance}\nPrice : {distance*5}")

class TruckDelivery(Delivery):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)

    def get_price(self,distance):
        print(f"Distance is : {distance}\nPrice : {distance*15}")

class DroneDelivery(Delivery):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)

    def get_price(self,distance):
        print(f"Distance is : {distance}\nPrice : {distance*20}")


b = BikeDelivery("kapil","rajwada",'rajmohalla')
b.get_price(10)
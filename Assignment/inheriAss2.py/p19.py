from abc import ABC, abstractmethod

class Courier(ABC):
    def __init__(self,name,source,destination):
        self.name = name 
        self.source= source
        self.destination = destination

    @abstractmethod
    def pricing(self):
        pass

class NormalCourier(Courier):
    def __init__(self,source,destination):
        super().__init__(name,source,destination)

    def pricing(self):
        print(f"Normal Courier(small and midium size) Price is : 230")
        print(f"Big jumbo parsal price is : 800 to 1000")

class ExpressCourier(Courier):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)
    
    def pricing(self):
        print(f"Normal Courier(small and midium size) Price is : 2300")
        print(f"Big jumbo parsal price is : 6800 to 8000")

class SameDayCourier(Courier):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)

    def pricing(self):
        print(f"Normal Courier(small and midium size) Price is : 1200")
        print(f"Big jumbo parsal price is : 3300 to 5000")


e = ExpressCourier("kapil","delhi","indore")
e.pricing()

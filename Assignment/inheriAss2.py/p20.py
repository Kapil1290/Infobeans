from abc import ABC, abstractmethod

class Ticket(ABC):
    def __init__(self,name,source,destination):
        self.name = name 
        self.source= source
        self.destination = destination

    @abstractmethod
    def pricing(self):
        pass

class SilverTicket(Ticket):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)

    def pricing(self):
        print(f"Silver Ticket Price is : 2000")

class GoldTicket(Ticket):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)
    
    def pricing(self):
        print(f"Normal Courier(small and midium size) Price is : 2300")

class PlatinumTicket(Ticket):
    def __init__(self,name,source,destination):
        super().__init__(name,source,destination)

    def pricing(self):
        print(f"Normal Courier(small and midium size) Price is : 1200")


e = SilverTicket("kapil","delhi","indore")
e.pricing()

from abc import ABC, abstractmethod

class Ticket(ABC):
    @abstractmethod
    def fares(self):
        pass


class Bus(Ticket):
    def fares(self):
        print("Price is 399")

class Train(Ticket):
    def fares(self):
        print("Price is 500")

class Flight(Ticket):
    def fares(self):
        print("Price is 899")

f = Flight()
f.fares()

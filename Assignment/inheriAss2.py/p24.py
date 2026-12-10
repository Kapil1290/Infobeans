from abc import ABC, abstractmethod

class RidePricing(ABC):
    @abstractmethod
    def price(self):
        pass


class NormalTime(RidePricing):
    def price(self):
        print("Normal Price : 10/per kilometer")

class PeakTime(RidePricing):
    def price(self):
        print("Normal Price : 20/per kilometer")

class RainTime(RidePricing):
    def price(self):
        print("Normal Price : 30/per kilometer")

n = NormalTime()
n.price()

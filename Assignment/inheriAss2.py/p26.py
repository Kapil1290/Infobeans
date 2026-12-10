from abc import ABC, abstractmethod

class BillCalc(ABC):
    def __init__(self,name,price):
        self.name = name
        self.price = price

    def calc(self):
        pass


class Resedential(BillCalc):
    def __init__(self,name,price):
        super().__init__(name,price)

    def calc(self):
        print(f"Your Price is : {self.price}")

class Commercial(BillCalc):
    def __init__(self,name,price):
        super().__init__(name,price)
    
    def calc(self):
        print(f"Your Price is : {self.price}")

class Agricultural(BillCalc):
    def __init__(self,name,price):
        super().__init__(name,price)

    def calc(self):
        print(f"Your Price is : {self.price}")

a = Agricultural("kapil",450)
a.calc()
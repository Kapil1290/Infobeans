from abc import ABC, abstractmethod

class Customer(ABC):
    def __init__(self,name,age,price):
        self.__name = name
        self.__age = age
        self.__price = price

    def get_amt(self):
        return self.__price
    
    @abstractmethod
    def calc_amt(self):
        pass

class RegularCustomer(Customer):
    def __init__(self,name,age,price):
        super().__init__(name,age,price)

    def calc_amt(self):
        amt = (5/100)*super().get_amt()
        print(f'Type: Regular\nPrice : {super().get_amt()-amt}')

class PremiumCustomer(Customer):
    def __init__(self,name,age,price):
        super().__init__(name,age,price)
    
    def calc_amt(self):
        amt = (10/100)*super().get_amt()
        print(f'Type: Premium\nPrice : {super().get_amt()-amt}')

class VIPCustomer(Customer):
    def __init__(self,name,age,price):
        super().__init__(name,age,price)

    def calc_amt(self):
        print("You save 20% as a VIP")
        amt = (20/100)*super().get_amt()
        print(f'Type: VIP\nPrice : {super().get_amt()-amt}')

v = VIPCustomer("kapil",22,1200)
v.calc_amt()
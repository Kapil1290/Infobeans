from abc import ABC, abstractmethod

class ElectricityBill(ABC):
    def __init__(self,name,units):
        self.__name = name
        self.__units = units 
    
    def get_amt(self):
        return self.__units

    @abstractmethod
    def calc_bill(self):
        pass


class Residential(ElectricityBill):
    def __init__(self,name,unit):
        super().__init__(name,unit)

    def calc_bill(self):
        print(f"Residential\nBill Units : {super().get_amt()}\nAmount : {super().get_amt()*5}")

class Commercial(ElectricityBill):
    def __init__(self,name,unit):
        super().__init__(name,unit)

    def calc_bill(self):
        print(f"Commercial\nBill Units : {super().get_amt()}\nAmount : {super().get_amt()*8}")

class Industrial(ElectricityBill):
    def __init__(self,name,unit):
        super().__init__(name,unit)

    def calc_bill(self):
        print(f"Industrial\nBill Units : {super().get_amt()}\nAmount : {super().get_amt()*12}")


c = Commercial("kapil",12)
c.calc_bill()

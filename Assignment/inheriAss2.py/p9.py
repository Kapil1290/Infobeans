from abc import ABC, abstractmethod

class FoodItem(ABC):
    def __init__(self,name,price):
        self.__customer_name = name
        self.__price = price

    def get_price(self):
        return self.__price
    
    @abstractmethod
    def bill_calc(self):
        pass

class VegFood(FoodItem):
    def __init__(self,name,price):
        super().__init__(name,price)

    def bill_calc(self):
        print(f" price : {super().get_price()}")
        print(f"Tax : {(5/100)*super().get_price()}")
        print(f"total net amout is : {(super().get_price())-(5/100)*super().get_price()}")

class NonVegFood(FoodItem):
    def __init__(self,name,price):
        super().__init__(name,price)

    def bill_calc(self):
        print(f" price : {super().get_price()}")
        print(f"Tax : {(12/100)*super().get_price()}")
        print(f"total net amout is : {(super().get_price())-(12/100)*super().get_price()}")

class Beverage(FoodItem):
    def __init__(self,name,price):
        super().__init__(name,price)

    def bill_calc(self):
        print(f" price : {super().get_price()}")
        print(f"Tax : {(18/100)*super().get_price()}")
        print(f"total net amout is : {(super().get_price())-(18/100)*super().get_price()}")


b = Beverage("kapil",1200)
b.bill_calc()
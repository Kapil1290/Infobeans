class Product:
    def __init__(self,id,product):
        self.__id = id
        self.__product = product
    def discount(self):
        pass

class Electrocics(Product):
    total = 0
    def __init__(self,id,product):
        super().__init__(id,product)

    def discount(self,price):
        print("You got 3% discount")
        print(f"Total bill : {price-(10/100)*price}")

class Grocery(Product):
    Electrocics.total = 0
    def __init__(self,id,product):
        super().__init__(id,product)
    def discount(self,price):
        print("You got 3% discount")
        print(f"Total bill : {price-(3/100)*price}")

class Clothing(Product):
    total = 0
    def __init__(self,id,product):
        super().__init__(id,product)
    def discount(self,price):
        print("You got 5% discount")
        print(f"Total bill : {price-(5/100)*price}")

c = Electrocics(100, "laptop")
c1 = Electrocics(102,"mouse")
c.discount(1200)
c1.discount(1100)

class Fooditem:
    def __init__(self,item,price):
        self.__item = item
        self.__price = price
    
    def __str__(self):
        return f"{self.__item}\n{self.__price*self.__quantity}"
    
    def cal_bill(self,quantity):
        self.__quantity = quantity
        return self.__price*self.__quantity

class Pizza(Fooditem):
    def __init__(self,price=120):
        super().__init__("Pizza",price)

class Burger(Fooditem):
    def __init__(self,price=120):
        super().__init__("Burger",price)
        
class Sandwich(Fooditem):
    def __init__(self,price=120):
        super().__init__("Sandwich",price)

s = Sandwich(120)
w = Pizza(200) 
b = Burger(100)
total_amount = s.cal_bill(12)+w.cal_bill(3)+b.cal_bill(5)
print(s)
print("="*20)
print(w)
print("="*20)
print(b)

print("="*20)


print(f"Total bill: {total_amount}")


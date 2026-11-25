class ProductNotFoundError(Exception):
    def __init__(self, mssg):
        self.__mssg = mssg


class Product:
    def __init__(self, product_id, name, price, category):
        self.__id = product_id
        self.__name = name
        self.__price = price
        self.__category = category

    # def __hash__(self):
    #     return hash(self.__id)

    def __eq__(self, obj):
        return self.__id == obj.__id

    def __str__(self):
        return f"Id: {self.__id}\nName: {self.__name}\nPrice: {self.__price}"
    
    def get_price(self):
        return self.__price

class ProductMgt:
    __product_collection = {}
    def __init__(self, product_id, name, price, category):
        if ProductMgt.check_exist(product_id):
            ProductMgt.__product_collection[product_id] = Product(product_id, name, price, category)

    # create add product method seperately instead inside the constructor


    def display_product(self):
        for i in ProductMgt.__product_collection:
            print(f"{i}: {ProductMgt.__product_collection[i]}")
            print("="*30)
    @staticmethod        
    def check_exist(product_id):
        if product_id in ProductMgt.__product_collection:
            try:
                raise ProductNotFoundError("Duplicate Id exception")
            except ProductNotFoundError as e:
                print(e)
        else:
            return True

    def sec_large_price(self):
        firMax = float('-inf')
        secMax = float('-inf')
        for product in ProductMgt.__product_collection:
            if ProductMgt.__product_collection[product].get_price()>firMax:
                secMax = firMax
                firMax = ProductMgt.__product_collection[product].get_price()
            elif firMax>ProductMgt.__product_collection[product].get_price()>secMax:
                secMax = ProductMgt.__product_collection[product].get_price()
        print(secMax)

    def top_high_price_product(self):
        top = int(input("Enter top amount product: "))
        for product in ProductMgt.__product_collection:
            if ProductMgt.__product_collection[product].get_price()>top:
                print(ProductMgt.__product_collection[product])
                

    def average_calc(self):
        total = 0
        if ProductMgt.__product_collection:
            for product in ProductMgt.__product_collection:
                total += ProductMgt.__product_collection[product].get_price()
            print(f"Average: {total/len(ProductMgt.__product_collection)}")
        else:
            print("Empty list")




p1 = ProductMgt(101, "Mouse", 100, "electrocis")
p2 = ProductMgt(102, "keyboard", 400, "electrocis")
p3 = ProductMgt(110, "laptop", 2000, "electrois")
p4 = ProductMgt(102, "palm oil", 2000, "grocery")
p5 = ProductMgt(109, "light bucket", 600, "electronics")

p1.display_product()
p1.sec_large_price()
p1.average_calc()
p1.top_high_price_product()



    
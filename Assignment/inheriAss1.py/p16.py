class User:
    def __init__(self,username,password):
        self.username = username
        self.password = password
        

class Seller(User):
    def __init__(self,store_name):
        self.store = store_name

    def update_shope(self,name):
        self.store = name

class PremiumSeller(User):
    def __init__(self):
        self.collection = []
    
    def add_product(self,product,quatity,id):
        self.collection.append({"stock":quatity,"product":product,"id":id})
        print("item added")
    def get_collection(self):
        print(self.collection)



u1 = PremiumSeller()
u1.add_product("electronics",12,101)
u1.add_product("mouse",22,200)
u1.get_collection()

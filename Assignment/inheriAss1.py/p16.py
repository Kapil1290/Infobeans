class User:
    def benefit(self):
        print("no benefit")

class Seller(User):
    def benefit(self):
        print("Seller: 4.3%")

class PremiumSeller(User):
    def benefit(self):
        print("Premium : 5.5%")

u1 = PremiumSeller()
u1.benefit()


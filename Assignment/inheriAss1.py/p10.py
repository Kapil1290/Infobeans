class Ticket:
    def __init__(self, name, movie):
        self.__name = name
        self.__movie = movie
    def price_of_ticket(self):
        pass

class GoldTicket(Ticket):
    def __init__(self,name,movie):
        super().__init__(name,movie)
    def price_of_ticket(self):
        print(f"GoldTicket Price : 2000/- only")

class PlatinumTicket(Ticket):
    def __init__(self,name,movie):
        super().__init__(name,movie)
    def price_of_ticket(self):
        print(f"Platinum Price : 700/- only")

class VIPTicket(Ticket):
    def __init__(self,name,movie):
        super().__init__(name,movie)
    def price_of_ticket(self):
        print(f"VIP Price : 3000/- only")


g = GoldTicket("aditya","mr india")
g.price_of_ticket()



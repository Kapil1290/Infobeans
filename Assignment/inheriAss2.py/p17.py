from abc import ABC, abstractmethod

class Appliance(ABC):
    def __init__(self,model,price):
        self.model = model
        self.price = price

    @abstractmethod
    def behavior(self):
        pass
    def get_model(self):
        return self.model


class Fan(Appliance):
    def __init__(self,model,price):
        super().__init__(model,price)

    def behavior(self):
        print(f"Fan\nModel : {super().get_model()}")
        print("Fan is working....")
class AC(Appliance):
    def __init__(self,model,price):
        super().__init__(model,price)

    def behavior(self):
        print("AC is working....")
class WashingMachine(Appliance):
    def __init__(self,model,price):
        super().__init__(model,price)

    def behavior(self):
        print("Washing Machine is working....")

m = Fan("ZDM33",12000)
m.behavior()
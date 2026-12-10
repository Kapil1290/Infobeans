from abc import ABC , abstractmethod

class Insurance(ABC):
    @abstractmethod
    def premuim(self):
        pass

class HealthInsurance(Insurance):
    def premuim(self):
        print("prenuim is 100/month for 5 yr")
class CarInsurance(Insurance):
    def premuim(self):
        print("prenuim is 500/month for 3 yr")
class LifeInsurance(Insurance):
    def premuim(self):
        print("prenuim is 1000/month for 2 yr")

h = HealthInsurance()
h.premuim()
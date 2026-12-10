from abc import ABC, abstractmethod

class Subscription(ABC):
    def __init__(self):
        pass
    @abstractmethod
    def details(self):
        pass 

class BasicPlan(Subscription):
    def details(self):
        print("299/month plan")
        print("Screen Time : 6 hr/day")

class StandardPlan(Subscription):
    def details(self):
        print("599/month plan")
        print("Screen Time : 10 hr/day")

class PremiumPlan(Subscription):
    def details(self):
        print("1099/month plan")
        print("Screen Time : 15 hr/day")


p = PremiumPlan()
p.details()
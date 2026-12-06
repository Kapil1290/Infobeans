from abc import ABC,abstractmethod
import time

class Employee(ABC):
    def __init__(self, name):
        self.name = name

class FullTimeEmployee(Employee):
    def __init__(self,name,attandance):
        super().__init__(name,attandance)
    
    def attandance_differ(self,days_a_month):
        per_day = 1000
        if days_a_month//30==0:
            print(f"Total salary : {days_a_month*per_day}")
        else:
            month = days_a_month%30
            days = days_a_month-(month*30)
            total = (month*(per_day*30))+days*per_day
            print(f"Total salary : {total}")
        

class PartTimeEmployee(Employee):
    def __init__(self,name):
        super().__init__(name)
    
    def attandance_differ(self,days_a_month):
        per_day = 850
        if (days_a_month//30==0) :
            print(f"Total salary : {days_a_month*per_day}")
        else:
            month = days_a_month%30
            days = days_a_month-(month*30)
            total = (month*(per_day*30))+days*per_day
            print(f"Total salary : {total}") 



class ContractEmployee(Employee):
    def __init__(self,name):
        super().__init__(name)
    
    def attandance_differ(self,days_a_month):
            per_day = 600
            if days_a_month//30==0:
                print(f"Total salary : {days_a_month*per_day}")
            else:
                month = days_a_month%30
                days = days_a_month-(month*30)
                total = (month*(per_day*30))+days*per_day
                print(f"Total salary : {total}")


c = ContractEmployee("kapil")
c.attandance_differ(31)
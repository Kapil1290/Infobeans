from abc import ABC, abstractmethod

class TaxPayer(ABC):
    def __init__(self,name,age,salary):
        self.__name = name 
        self.__age = age
        self.__salary = salary

    def get_salary(self):
        return self.__salary
    
    def set_salary(self,tax):
        self.__salary -= tax

    @abstractmethod
    def calc_salary(self):
        pass

# 10% after salary = 1200000
class GovernmentEmployee(TaxPayer):  
    def __init__(self,name,age,salary):
        super().__init__(name,age,salary)


    def calc_salary(self):
        tax = (10/100)*super().get_salary()
        print(f"Total tax payable is : {tax}/yr")
        super().set_salary(tax)
        print(f"Your salary is  : {ssuper().get_salary()} after tax")
        
# 12% after salary = 1200000
class PrivateEmployee(TaxPayer):  
    def __init__(self,name,age,salary):
        super().__init__(name,age,salary)
    
    def calc_salary(self):
        tax = (12/100)*super().get_salary()
        print(f"Total tax payable is : {tax}/yr")
        super().set_salary(tax)
        print(f"Your salary is  : {ssuper().get_salary()} after tax")
        
# 9% after salary = 1200000
class Freelancer(TaxPayer):
    def __init__(self,name,age,salary):
        super().__init__(name,age,salary)

    def calc_salary(self):
        tax = (9/100)*super().get_salary()
        print(f"Total tax payable is : {tax}/yr")
        super().set_salary(tax)
        print(f"Your salary is  : {super().get_salary()} after tax")
        

f = Freelancer("kapil",22,2300000)

f.calc_salary()
 

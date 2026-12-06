from abc import ABC, abstractmethod

class Loan(ABC):
    def __init__(self,name,principal,time):
        self.__name = name
        self.__principal = principal
        self.__time = time

    def get_time(self):
        return self.__time

    def get_principal(self):
        return self.__principal

    @abstractmethod
    def interest_calc(self):
        pass

class HomeLoan(Loan):
    def __init__(self,name,principal,time):
        super().__init__(name,principal,time)

    def interest_calc(self):
        print("--------HomeLoan--------")
        interest = (super().get_principal() * super().get_time() * 10)/100
        print(f"Interest is : {interest}")

class CarLoan(Loan):
    def __init__(self,name,principal,time):
        super().__init__(name,principal,time)

    def interest_calc(self):
        print("-------Carloan-------")
        interest = (super().get_principal() * super().get_time() * 8)/100
        print(f"Interest is : {interest}")

class EducationLoan(Loan):
    def __init__(self,name,principal,time):
        super().__init__(name,principal,time)

    def interest_calc(self):
        print("-------Education--------")
        interest = (super().get_principal() * super().get_time() * 3)/100
        print(f"Interest is : {interest}")

e = EducationLoan("kapil",120000,3)
e.interest_calc()

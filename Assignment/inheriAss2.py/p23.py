from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self,name,balance):
        self.__name = name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self,amt):
        self.__balance -= amt

    @abstractmethod
    def withdraw(self):
        pass


class SavingAccount(Account):
    def __init__(self,name,balance):
        super().__init__(name,balance)

    def withdraw(self,amt):
        if amt > 25000:
            print("You exited the limit for withdraw.....")
            return
        if super().get_balance()>=amt:
            super().set_balance(amt)
            print("withdraw done....")
        else:
            print("Insufficient amount .....")
            


class CurrentAccount(Account):
    def __init__(self,name,balance):
        super().__init__(name,balance)

    def withdraw(self,amt):
        if amt > 1000000:
            print("You exited the limit for withdraw.....")
            return
        if super().get_balance()>=amt:
            super().set_balance(amt)
            print("withdraw done....")
        else:
            print("Insufficient amount .....")


saving = SavingAccount("kapil", 12000)
saving.withdraw(11000)

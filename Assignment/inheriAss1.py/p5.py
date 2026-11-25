class BankAccount:
    def __init__(self, name, account_number, amount):
        self.__name = name
        self.__acc_num = account_number
        self.__amount = amount

    def get_amt(self):
        return self.__amount
    def set_amt(self, amt):
        self.__amount -= amt
    def withdrawing(self):
        pass

class saving_account(BankAccount):
    def __init__(self,name,account_number,amount):
        super().__init__(name,account_number, amount)
    def withdrawing(self):
        print("saving acccount")
        amt = float(input("Enter amount for withdraw: "))
        if super().get_amt()> amt:
            if amt<=25000:
                super().set_amt(amt)
                print("amount deducted...")
            else:
                print("Insufficient amount")
        else:
            print("Insufficient amount")

class current_account(BankAccount):
    def __init__(self,name,account_number,amount):
        super().__init__(name,account_number, amount)
    def withdrawing(self):
        print("Current account")
        print("your can only withdraw 10,00000+/day")
        amt = float(input("Enter amount to withdraw: "))
        if super().get_amt()>amt:
            if amt<100000:
                super().set_amt(amt)
                print("amount deducted")
            else:
                print("you crossed the limit of your daily transaction")
        else:
            print("Insufficient balance...")
        
            

s = saving_account("kapil", 8475976867, 1200000)
c = current_account("kapil", 8475976867, 1200000)
# def x():
#     print("hello")
# s.withdrawing = x
c.withdrawing()
s.withdrawing()
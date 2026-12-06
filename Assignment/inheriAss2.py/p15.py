from abc import ABC, abstractmethod
import time

class Payment(ABC):
    def __init__(self,name,acc_no):
        self.__name = name
        self.__acc = acc_no

    @abstractmethod
    def payment_process(self):
        pass


class CreditCard(Payment):
    def __init__(self,name,acc_no):
        super().__init__(name,acc_no)

    def payment_process(self):
        print('payment processing.')
        time.sleep(1)
        print('payment processing..')
        time.sleep(1)
        print('payment processing...')
        time.sleep(1)
        print('payment processing done.....via credit')

class DebitCard(Payment):
    def __init__(self,name,acc_no):
        super().__init__(name,acc_no)

    def payment_process(self):
        print('payment processing.')
        time.sleep(1)
        print('payment processing..')
        time.sleep(1)
        print('payment processing...')
        time.sleep(1)
        print('payment processing done.....via Debit')

class UPI(Payment):
    def __init__(self,name,acc_no):
        super().__init__(name,acc_no)

    def payment_process(self):
        print('payment processing.')
        time.sleep(1)
        print('payment processing..')
        time.sleep(1)
        print('payment processing...')
        time.sleep(1)
        print('payment processing done.....via UPI')

c = CreditCard("jayesh",1213)
c.payment_process()
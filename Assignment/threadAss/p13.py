from threading import Thread, RLock


class Bank(Thread):
    def __init__(self,balance):
        self.__balance = balance
        self.rlock = RLock()

    def withdraw(self,amt):
        self.rlock.acquire()
        if amt <= self.__balance:
            self.__balance -= amt
            self.display_balance()
            print("withdraw amt")
        else:
            print("Balance Insufficient!!!!")
        self.rlock.release()

    def deposit(self, amt):
        self.rlock.acquire()
        self.__balance += amt
        self.display_balance()
        self.rlock.release()
        print("Amount deposited....")

    def display_balance(self):
        self.rlock.acquire() 
        print(f"Current Data : {self.__balance}")
        self.rlock.release()

b = Bank(12000)
t1 = Thread(target=b.withdraw, args=(1000,))
t2 = Thread(target=b.withdraw, args=(12000,))
t3 = Thread(target=b.deposit, args=(13000,))

t1.start()
t2.start()
t3.start()
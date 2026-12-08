from threading import Thread, Lock
import threading
import time

class Account(Thread):
    balance = 10000
    def __init__(self):
        self.lock = Lock()

    def balance_detail(self, withdraw=None, deposit=None):
        self.lock.acquire()
        if withdraw!=None and withdraw <= Account.balance:
            Account.balance -= withdraw
        elif deposit != None:
            Account.balance += deposit
        print(Account.balance,"\n")
        print(f"thread : {threading.current_thread().name}")
        self.lock.release()
        
acc = Account()
t2 = Thread(target=acc.balance_detail, args=(None, 1000))
t1 = Thread(target=acc.balance_detail, args=(1200, None))


t1.start()
t2.start()

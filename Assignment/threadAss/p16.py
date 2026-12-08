from threading import Thread, Lock
import threading

class Counter(Thread):
    def __init__(self):
        self.counter = 0
        self.lock = Lock()

    def increment(self):
        self.lock.acquire()
        self.counter+=1
        self.lock.release()

    def decrement(self):
        self.lock.acquire()
        self.counter-=1
        self.lock.release()

    def get_value(self):
        print(self.counter)

c = Counter()
t1 = Thread(target=c.increment)
t2 = Thread(target=c.increment)
t3 = Thread(target=c.increment)
t4 = Thread(target=c.increment)
t5 = Thread(target=c.decrement)
t6 = Thread(target=c.decrement)
t7 = Thread(target=c.decrement)
t8 = Thread(target=c.decrement)

t1.start()
t2.start()
t3.start()
t4.start()
t5.start()
t6.start()
t7.start()
t8.start()

c.get_value()
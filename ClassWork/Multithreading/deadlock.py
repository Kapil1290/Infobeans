from threading import Thread, Lock
import time

class A(Thread):
    def __init__(self):
        self.lock = Lock()

    def m1(self,b_obj):
        self.lock.acquire()
        print("hello from class A and method m1\n")
        b_obj.p1(self)
        self.lock.release()



class B(Thread):
    def __init__(self):
        self.lock = Lock()

    def p1(self,a_obj):
        self.lock.acquire()
        print("hello from class B and method p1")
        a_obj.m1(self)
        self.lock.release()

a = A()
b = B()

t1 = Thread(target=a.m1, args=(b,))
t2 = Thread(target=b.p1, args=(a,))

t1.name = "Thread-1"
t2.name = "Thread-2"

t1.start()
t2.start()
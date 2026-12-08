from threading import Thread,Lock
import threading

class ListUpdation(Thread):
    def __init__(self):
        self.lock = Lock()
        self.data = []

    def list_operation(self, elements):
        self.lock.acquire()
        self.data.extend(elements)
        self.lock.release()
        print(self.data)

    
l = ListUpdation()
t1 = Thread(target=l.list_operation, args=([12,33,2],))
t2 = Thread(target=l.list_operation, args=([1,35,9],))
t3 = Thread(target=l.list_operation, args=([4,5]))
t1.start()
t2.start()
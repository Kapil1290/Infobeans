from threading import Thread, Lock
import threading
counter = 0

class count(Thread):
    
    def __init__(self):
        self.lock = Lock()

    # with lock
    def counting(self):
        self.lock.acquire()
        global counter
        while counter<=100:
            counter+=1
            print(f"{threading.current_thread().name} counter : {counter}")
        self.lock.release()

    # without lock
    def counting(self):
        global counter
        while counter<=100:
            counter+=1
            print(f"{threading.current_thread().name} counter : {counter}")

c = count()
t1 = Thread(target=c.counting)
t2 = Thread(target=c.counting)

t1.start()
t2.start()





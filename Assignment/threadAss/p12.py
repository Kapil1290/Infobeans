from threading import Thread,Lock
import threading


class Problem(Thread):
    def __init__(self):
        self.lock = Lock()
        self.queue = []

    def producer(self):
        self.lock.acquire()
        for i in range(1,11):
            self.queue.append(i)
            print(f"Generated : {i}")
        self.queue.append(None)
        self.lock.release()

    def consumer(self):
        self.lock.acquire()
        while True:
            ele = self.queue[0]
            self.queue.pop(0)
            if ele == None:
                break
            print(f"Consumed : {ele}")
        self.lock.release()

problem = Problem()
t1 = Thread(target=problem.producer)
t2 = Thread(target=problem.consumer)
t1.start()
t2.start()
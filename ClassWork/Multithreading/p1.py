from threading import Thread
import time
class first(Thread):
    def run(self):
        for _ in range(3):
            print("Thread-1")

class second(Thread):
    def run(self):
        for _ in range(3):
            print("Thread-2")      

fir = first()
sec = second()
 
fir.start()
time.sleep(1)
sec.start()
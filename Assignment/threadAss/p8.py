import threading
import time

def task():
    print(f"Thread : {threading.current_thread().name}")

t1 = threading.Thread(target=task)
t2 = threading.Thread(target=task)
t1.start()
time.sleep(2)
t2.start()
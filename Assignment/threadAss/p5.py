import threading

def task(start, end):
    for i in range(start, end+1):
        print(i)
    

t1 = threading.Thread(target=task, args=(1,10))
t2 = threading.Thread(target=task, args=(11,20))

t1.start()
t1.join()
t2.start()
t2.join()
print(threading.main_thread())

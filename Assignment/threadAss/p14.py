from threading import Thread, RLock

rlock = RLock()

count= 0
# the problem of deadlock

# def m1():
#     lock1.acquire()
#     print("inside the m1")
#     m2()
#     lock1.release()

# def m2():
#     lock2.acquire()
#     print("inside the m2")
#     m1()
#     lock2.release()

count = 0
rlock = RLock()

def m1():
    global count
    rlock.acquire()
    if count <= 5:
        print("inside the m1")
        count+=1
        m2()
    rlock.release()

def m2():
    global count
    rlock.acquire()
    if count <= 5:
        print("inside the m2")
        count+=2
        m1()
    rlock.release()

t1 = Thread(target=m1)
t2 = Thread(target=m2)
t1.start()
t2.start()
t1.join()
t2.join()
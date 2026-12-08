import threading

def m1():
    for i in range(1,11):
        print(i," ",end="")
    print("")

def m2():
    for i in range(65,75):
        print(chr(i)," ",end="")



t1 = threading.Thread(target=m1)
t2 = threading.Thread(target=m2)
t1.start()
t1.join()
t2.start()
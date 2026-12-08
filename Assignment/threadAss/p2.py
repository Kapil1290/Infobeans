import threading


class NumberThread(threading.Thread):
    def run(self):
        for i in range(1,21):
            print(i,"\n")

n1 = NumberThread()
n2 = NumberThread()
n3 = NumberThread()

n1.start()
n1.join()
n2.start()
n3.start()
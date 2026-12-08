import threading

class ThreadDetails(threading.Thread):
    def details(self):
        print(f"Thread name : {threading.current_thread().name}")
        print(f"Thread ID : {threading.Thread.ident}\n")
        print(f"Main thread : {threading.main_thread()}\n")
        print(f"Is alive : {self.is_alive()}")


task = ThreadDetails()
t1 = threading.Thread(target=task.details)
t2 = threading.Thread(target=task.details)
t3 = threading.Thread(target=task.details)
t1.start()
t2.start()
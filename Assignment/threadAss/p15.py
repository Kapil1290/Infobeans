from threading import Thread, Lock
import threading

class Ticket(Thread):
    selected = []
    def __init__(self):
        self.__total_seats = 10
        self.lock = Lock()

    def booking(self):
        self.lock.acquire()
        if self.__total_seats > 0:
            self.__total_seats -= 1
            print(f"{threading.current_thread().name}")
            Ticket.selected.append(threading.current_thread().name)
        self.lock.release()

ticket = Ticket()
t1 = Thread(target=ticket.booking)

t2 = Thread(target=ticket.booking)
t3 = Thread(target=ticket.booking)
t4 = Thread(target=ticket.booking)
t5 = Thread(target=ticket.booking)
t6 = Thread(target=ticket.booking)
t7 = Thread(target=ticket.booking)
t8 = Thread(target=ticket.booking)
t9 = Thread(target=ticket.booking)
t10 = Thread(target=ticket.booking)
t11 = Thread(target=ticket.booking)
t12 = Thread(target=ticket.booking)
t13 = Thread(target=ticket.booking)
t14 = Thread(target=ticket.booking)
t15 = Thread(target=ticket.booking)
t16 = Thread(target=ticket.booking)


t1.name = "t1"
t2.name = "t2"
t3.name = "t3"
t4.name = "t4"
t5.name = "t5"
t6.name = "t6"
t7.name = "t7"
t8.name = "t8"
t9.name = "t9"
t10.name = "t10"
t11.name = "t11"
t12.name = "t12"
t13.name = "t13"
t14.name = "t14"
t15.name = "t15"
t16.name = "t16"

t1.start()
t2.start()
t3.start()
t4.start()
t5.start()
t6.start()
t7.start()
t8.start()
t9.start()
t10.start()
t11.start()
t12.start()
t13.start()
t14.start()
t15.start()
t16.start()

print(Ticket.selected)
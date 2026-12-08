import threading

class Task(threading.Thread):
    def detail_saver(self,name, roll, marks):
        print(f"Name : {name}\n")
        print(f"Roll No. : {roll}\n")
        print(f"Marks : {marks}")


marks = {
    "math":12,
    "chemistry":13,
    "physics":18
}
name = "kapil"
roll = 101
t = Task()
t1 = threading.Thread(target=t.detail_saver, args= (name,roll,marks))

t1.start()
import threading
import time

class Feature(threading.Thread):

    def music_playing(self):
        print("Playing music.....\n")
        

    def download_file(self):
        time.sleep(1)
        print("downloading a file....\n")
        

    def send_email(self):
        time.sleep(2)
        print("sending a file.....\n")
        
f = Feature()
t1 = threading.Thread(target=f.download_file)
t2 = threading.Thread(target=f.music_playing)
t3 = threading.Thread(target=f.send_email)

t1.start()
t2.start()
t3.start()
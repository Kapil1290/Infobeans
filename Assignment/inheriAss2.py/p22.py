from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def notificate(self):
        pass


class EmailNotification(Notification):
    def notificate(self):
        print("Notification via Email....")

class SMSNotification(Notification):
    def notificate(self):
        print("Notification via SMS....")

class PushNotification(Notification):
    def notificate(self):
        print("Pushed a Notification....")

p = EmailNotification()
p.notificate()
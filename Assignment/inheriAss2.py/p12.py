from abc import ABC,abstractmethod
import time

class Authentication(ABC):
    def __init__(self,username, password):
        self.__username = username
        self.__password = password

    def get_user(self):
        return self.__username

    def get_pass(self):
        return self.__password

    @abstractmethod
    def login(self):
        pass

class OTPAuth(Authentication):
    def __init__(self,username,password):
        super().__init__(username,password)

    def login(self,username,password):
        if super().get_user()==username and super().get_pass()==password:
            print(".")
            time.sleep(1)
            print("..")
            time.sleep(1)
            print("...")
            time.sleep(1)
            print("You loggedIn....Via OTP")
        else:
            print(".")
            time.sleep(1)
            print("..")
            print("Invalid Credentials.....")

class GoogleAuth(Authentication):
    def __init__(self,username,password):
        super().__init__(username,password)

    def login(self,username,password):
        if super().get_user()==username and super().get_pass()==password:
            print(".")
            time.sleep(1)
            print("..")
            time.sleep(1)
            print("...")
            time.sleep(1)
            print("You loggedIn....Via GoogleAuth")
        else:
            print(".")
            time.sleep(1)
            print("..")
            time.sleep(1)
            print("Invalid Credentials.....")

class FingerprintAuth(Authentication):
    def __init__(self,username,password):
        super().__init__(username,password)

    def login(self,username,password):
        if super().get_user()==username and super().get_pass()==password:
            print(".")
            time.sleep(1)
            print("..")
            time.sleep(1)
            print("...")
            time.sleep(1)
            print("You loggedIn....Via FingerPrintAuth")
        else:
            print(".")
            time.sleep(1)
            print("..")
            print("Invalid Credentials.....TRY AGAIN")

g = GoogleAuth("kapil@gmail.com","kapil@@1212")
g.login("kapil@gmail.com","kapil@@212")

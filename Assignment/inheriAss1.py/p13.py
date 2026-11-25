class Device:
    def __init__(self,brand,model):
        self.__brand = brand
        self.__model = model
        self.__is_on = False

    def on_off(self):
        if not self.__is_on :
            self.__is_on = True
        else:
            self.__is_on = False

    

class SmartDevice(Device):
    def __init__(self,brand,model,wifi=False):
        super().__init__(brand,model)
        self.__wifi = wifi

    def get_wifi(self):
        return self.__wifi

    def connect_wifi(self, password):
        if not self.__wifi and password=="kapil@112":
            self.__wifi = True
            print("connected")
        else:
            print("invalid password")

    def disconnect_wifi(self):
        if self.__wifi:
            self.__wifi = False
            print("disconnected")
    

class SmartTV(SmartDevice):
    def __init__(self,brand,model,screen_size):
       super().__init__(brand,model)
       self.__screen = screen_size

    def launch_app(self):
        if super().get_wifi():
            print("app launched with wifi")
        else:
            print("connect to wifi first")

    

sm = SmartDevice("samsung", "A3E", False)
sm.on_off()
sm.connect_wifi("kapil@112")
sm.disconnect_wifi()
st = SmartTV("asus", "idea1", 12.8)
st.connect_wifi("kapil@112")
st.launch_app()




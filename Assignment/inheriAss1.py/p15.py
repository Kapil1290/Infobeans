class Player:
    def __init__(self,name,age):
        self.__name = name 
        self.__age = age

    def get_name(self):
        return self.__name
class CricketPlayer:
    def __init__(self,name,age,player_type):
        super().__init__(name,age)
        self.__player_type = player_type

class Captain(CricketPlayer):
    def __init__(self,name,age,player_type,run_rate,odi_run):
        super().__init__(name,age,player_type)
        self.__run_rate = run_rate
        self.__odi_run = odi_run

    def duty(self):
        print(f"{super().get_name()}")
        return self.__run_rate, self.__odi_run    

cap = Captain("dhoni",32,"batman",300, 400)
rate, odi = cap.duty()
print(f"rate:{rate}\n odi:{odi}")



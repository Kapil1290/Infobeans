from ABC import abc, abstractmethod

class Car(ABC):
    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model

    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model    

    @abstractmethod
    def accelerate(self):
        pass

    def start(self):
        print("CAr is starting...")

    def stop(self):
        print("Car is stopping...")


class Manual_Car(Car):
    def __init__(self, brand, model):
        super().__init__(brand, model)
        self.__speed = 0
    
    def get_brand(self):
        return super().get_brand()
    

    def accelerate(self):
        print("accelerate efficiency.... 2.7 ml patrol  down")

    

class Electric_Car(Car):
    def __init__(self, brand, model):
        super().__init__(brand, model)
    
    def get_brand(self):
        return super().get_brand()

    def accelerate(self):
        print("accelerate efficiency.... 1.2mhg batttery down")  
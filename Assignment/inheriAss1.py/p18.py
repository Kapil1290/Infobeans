class Vehicle:
    def start(self):
        print("starting...")

    def stop(self):
        print("stopping")
    

class InsurancedVehicle(Vehicle):
    def need_insurance(self):
        print("Insurance need")

class Car(InsurancedVehicle):
    def charge(self):
        print("need charge to start")

c = Car()
c.start()
c.need_insurance()
c.charge()


from abc import ABC, abstractmethod


class Patient(ABC):
    def __init__(self,patient_name,gardian_name,id):
        self.name = patient_name
        self.gardian = gardian_name

    @abstractmethod
    def total_charge(self):
        pass

class GeneralPatient(Patient):
    def __init__(self,name,gardian,id):
        super().__init__(name,gardian,id)

    def total_charge(self,days):
        charge = 1000
        print(f"Total charge : {charge*days}")

class ICUPatient(Patient):
    def __init__(self,name,gardian,id):
        super().__init__(name,gardian,id)

    def total_charge(self,days):
        charge = 5000
        print(f"Total charge : {charge*days}")

class EmergencyPatient(Patient):
    def __init__(self,name,gardian,id):
        super().__init__(name,gardian,id)

    def total_charge(self,days):
        charge = 2000
        print(f"Total charge : {charge*days}")

e = EmergencyPatient("golu","pappy sharma",101)
e.total_charge(12)
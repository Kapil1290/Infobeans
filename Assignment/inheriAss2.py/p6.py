from abc import ABC, abstractmethod

class Exam(ABC):
    def __init__(self,name,roll):
        self.__name = name
        self.__roll = roll
    
    @abstractmethod
    def calc_marks(self,total_marks):
        pass



class MCQExam(Exam):
    def __init__(self,name,roll):
        super().__init__(name,roll)
    
    def calc_marks(self,total_marks):
        print(f"Your marks are : {total_marks} out of 60")
        print(f"Your got {total_marks/60*100}%")
class PracticalExam(Exam):
    def __init__(self,name,roll):
        super().__init__(name,roll)

    def calc_marks(self,total_marks):
        print(f"Your marks are : {total_marks} out of 20")
        print(f"Your got {total_marks/20*100}%")

class VivaExam(Exam):
    def __init__(self,name,roll):
        super().__init__(name,roll)

    def calc_marks(self,total_marks):
        if total_marks<=20:
            print(f"Your marks are : {total_marks} out of 20")
            print(f"Your got {total_marks/20*100:.2f}%")
        else:
            print("invalid marks!!!!!!!!")

v = VivaExam("arjun",101)
v.calc_marks(15)
m = MCQExam("herina",102)
m.calc_marks(19)
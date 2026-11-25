class Person:
    def thesisInfo(self):
        pass

class Student(Person): 
    def __init__(self):
        self.__thesis = []
    def add_thesis(self,name,sub,roll):
        self.__thesis.append({"name":name,"sub":sub,"roll":roll})
        print("thesis added.....")
    def get_all(self):
        return self.__thesis


class GraduateStudent(Student):
    def __init__(self,name,sub,roll):
        self.__thesis = []
        super().add_thesis(name,sub,roll)
    

s = Student()
s.add_thesis("kapil","os",123)
print(s.get_all())
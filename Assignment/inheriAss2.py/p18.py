from abc import ABC,abstractmethod

class Student(ABC):
    def __init__(self,name,roll,course):
        self.__name = name
        self.__roll = roll


class CollegeStudent(Student):
    def __init__(self,name,roll,course):
        super().__init__(name,roll,course)

    def grade_calc(self,marks):
        sum = 0
        for i in marks:
            sum += i
        percent = (sum/500)*10
        print(f"You obtained {percent} SGPA")


class SchoolStudent(Student):
    def __init__(self,name,roll,course):
        super().__init__(name,roll,course)

    def grade_calc(self,marks):
        sum = 0
        for i in marks:
            sum += i
        percent = (sum/500)*100
        print(f"You obtained {percent:.2f}%")

std = SchoolStudent("nitesh",101,"b.tech")
std.grade_calc([94,85,67,87,85])

clg =CollegeStudent("naman",102,"bca")
clg.grade_calc([94,85,67,87,85])



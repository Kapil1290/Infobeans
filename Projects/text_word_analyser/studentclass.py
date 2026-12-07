

class Student1:
    def __init__(self,name,roll,course):
        self.__name = name
        self.__roll = roll
        self.__course = course

    def get_roll(self):
        return self.__roll

    def to_dict(self):
        return {
            "std_name":self.__name,
            "std_roll":self.__roll,
            "std_course":self.__course
        }

    @classmethod
    def form_obj(cls,data):
        return cls(data['std_name'],data['std_roll'],data['std_course'])

    
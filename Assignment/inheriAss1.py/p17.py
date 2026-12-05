class Course:
    def __init__(self,name,domain,duration):
        self.name = name
        self.domain = domain
        self.duration = duration

    def get_list(self):
        pass

class ProgrammingCourse:
    def __init__(self,name,domain,duration,price):
        super().__init__(name,domain,duration)
        self.price = price
    


class PythonCourse:
    __register = []
    def __init__(self,name,domain,duration,price):
        super().__init__(name,domain,duration,price)
        PythonCourse.__register.append({"name":name,"domain":domain,"duration":duration,})
    def get_python_course(self):



python = PythonCourse()
python.certificate()

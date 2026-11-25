class Father:
    def __init__(self,fname,mname,*k):
        self.__fname = fname
        super().__init__(mname)
    
    def display(self):
        return f"{self.__fname}\n"

    def get_f(self):
        return self.__fname
    

class Mother:
    def __init__(self, Mname):
        self.__Mname = Mname


    def display(self):
        return f"{self.__fname}\n"
    
    def get_m(self):
        return self.__Mname
    
class Child(Father, Mother):
    def __init__(self,fname,mname,cname):
        # Father.__init__(self,fname)
        # Mother.__init__(self,mname)
        self.__Cname = cname
        super().__init__(fname,mname)
        

    def display(self):
        print("="*20)
        return f"Father: {super().get_f()}\nMother: {super().get_m()}\nStudent: {self.__Cname}"

c = Child("Mukesh","saraswati","kapil")
print(c.display())

class Employee:
    def __init__(self,id,name,city,number):
        self.__id = id
        self.__name = name 
        self.__city = city
        self.__number = number 

    def __str__(self):
        return f"id:{self.__id}\nname:{self.__name}"
    
    def __getstate__(self):
        return {
            "emp_id":self.__id,
            "emp_name":self.__name,
            "emp_city":self.__city
        }

    def __setstate__(self, state):
        print(state)
        self.__id = state["emp_id"]
        self.__name = state["emp_name"]
        self.__city = state['emp_city']



    
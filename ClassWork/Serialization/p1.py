# Serialization --> converting object data to byte stream
import employee
import pickle

def loading_data():
    try:
        with open('company.p','wb') as f:
            obj = employee.Employee(103,"rahul","delhi",29220065)
            pickle.dump(obj,f) # serial
            print("done")
    except OSError as e:
        print(e)

def extract_data():
    try:
        with open('company.p','rb') as f:
            while True:
                data = pickle.load(f)
                print(data)
    except EOFError as  e:
       pass

# if "__main__" == __name__:
loading_data()
extract_data()
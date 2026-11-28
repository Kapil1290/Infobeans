import employee
import json
import os


name = input("Enter name: ")
id = int(input("enter id: "))
city = input("enter address: ")
obj = employee.Employee(name,id,city)

emp = []

try:
    if os.path.exists('emp.json') and os.path.getsize("detail.json") != 0:
        with open('emp.json','r') as f:
            data = json.load(f)
            data.append(obj.__dict__)
            with open('emp.json','w') as f:
                json.dump(data,f,indent=5)
            print("operation done....")
    else:
        with open('emp.json','w') as  f:
            json.dump(emp,f)
            print("first time obj feeding done...")
except OSError as e:
    print(e)
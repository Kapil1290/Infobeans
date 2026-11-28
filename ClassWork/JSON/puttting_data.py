import json
import os

name = input("Enter name: ")
id = int(input("enter id: "))
add = input("enter address: ")

p = {"name":name,"id":id,"add":add}

col = []


if os.path.exists('detail.json'):
    with open('detail.json','r') as f:
        data = json.load(f)
        data.append(p)
    with open('detail.json','w') as f:
        json.dump(data,f,indent=4)
else:
    with open('detail.json','w') as f:
        json.dump(col,f)
print(len(data))
    

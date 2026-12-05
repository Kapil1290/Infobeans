import requests
import json

response = requests.get("https://dummyjson.com/recipes")
data = response.json()  
# print(type(response.text))
# print(response.text)

print(data)

try:
    with open('recipe.json','w') as f:
        json.dump(data,f,indent=5)
        print("done feeded...")
except OSError as e:
    print(e)
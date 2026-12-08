with open('file.txt','w') as f:
    f.write("Python is the highlevel and python works faster as well as python has vast ecosystem")

with open('file.txt','r+') as f:
    data = f.read()
    data = data.replace("Python","Java")
    f.seek(0)
    data = data.replace("python","java")
    print(data)
    with open('file.txt','w') as f:
        f.seek(0)
        f.write(data)
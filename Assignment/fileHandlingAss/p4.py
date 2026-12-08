def append_file():
    data = input("Enter something to write in file : ")
    with open('file.txt','a+') as f:
        if f.read(1)=="" or f.read():
            f.write(data)
        else:
            f.write(" ")
            f.write(data)
append_file() 
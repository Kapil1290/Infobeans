with open('notes.txt','w') as f:
    f.write("This is the Atitude-boy....")
    #cursor is at last of the file
    print(f"Cursor Position is : {f.tell()}")

    with open("notes.txt",'r+') as f:
        # cursor is at first using the seek(1)
        f.seek(11)  # start from 1
        # after moving cursor we are reading the data with quatity 2 character as mention in the below statement
        print(f"Character is : {f.read(8)}")
        f.seek(20)
        print(f"character is : {f.read(3)}") 
        f.seek(25)
        data = f.read()
        print(data)
        f.write("MIni")
        f.write(data)
            




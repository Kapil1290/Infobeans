while True:
    print("---------NOTES---------")
    print("1 - For add student to data")
    print("2 - for search to data")
    print("3 - for update the file")
    print("4 - for EXIT")
    ch = int(input("Enter your choice : "))

    if ch==1:
        name = input("Enter your name : ")
        roll = int(input("Enter your roll No. : "))
        marks = int(input("Enter your marks"))
        roll = str(roll)
        data = f"{roll} | {name} | {marks}"

        with open('file.txt','r') as f:
            if f.read()=="":
                with open('file.txt','w') as f:
                    f.write(data)
                    f.write("\n")
            else:
                with open('file.txt','a') as f:
                    f.write(data)
                    f.write("\n")
                    print("Data added....")

    elif ch==2:
        roll = input("Enter roll No : ")
        try:
            with open('file.txt','r') as f:
                
                line = f.readline()
                line = line.strip()
                print("="*20)
                if line[0:3] == roll:
                    print(line)
                    
                else:  
                    while line != "":
                        backup = f.tell()
                        if roll == f.read(3):
                            f.seek(backup)
                            print(f.read(18))
                            break
                        line = f.readline()
                    else:
                        print("Not record present...")
                print("="*20)
        except EOFError as e:
            print(e)


    elif ch==3:
        while True:
            print("1-nameUpdating | 2-marks | 3-exit")
            ch = input("Enter choice : ")

            if ch == "1":
                name = input("Enter name : ")
                roll = input("Enter roll : ")
                print("="*20)
                with open('file.txt','r') as f:
                    lines = f.readlines()
                    status = False
                    for i in range(len(lines)):
                        if lines[i][:3] == roll:
                            marks = lines[i][-3:]
                            lines[i] = f"{roll} | {name} | {marks}"
                            status = True
                            break
                    if status:
                        with open('file.txt','w') as f:
                            f.writelines(lines)
                            print("Data Updated successfully...")
                    else:
                        print("Data not found")
                print("="*20)

            elif ch=="2":
                marks = input("Enter marks to update : ")
                roll = input("Enter roll : ")
                print("="*20)
                with open('file.txt','r') as f:
                    lines = f.readlines()
                    status = False
                    for i in range(len(lines)):
                        if lines[i][:3] == roll:
                            remain = lines[i][0:len(lines[i][:])-5]
                            print(remain)
                            lines[i] = f"{remain} | {marks}\n"
                            status = True
                            break
                    if status:
                        with open('file.txt','w') as f:
                            f.writelines(lines)
                            print("Data Updated successfully...")
                    else:
                        print("Data not found")
                print("="*20)
            elif ch=="3":
                exit
    else:
        break



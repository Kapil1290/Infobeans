while True:
    print("---------NOTES---------")
    print("1 - For write the file")
    print("2 - for append the file")
    print("3 - for read the file")
    print("4 - for EXIT")
    ch = int(input("Enter your choice : "))

    if ch==1:
        data = input("Enter data to write the file : ")
        with open('file.txt','w') as f:
            f.write(data)
            print("Writing done")
    elif ch==2:
        data = input("Enter data to append the file : ")
        with open('file.txt','a') as f:
            f.write(data)
            print("Append done")
    elif ch==3:
        with open("file.txt") as f:
            data = f.read()


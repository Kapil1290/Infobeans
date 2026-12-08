count = 0

while True:
    with open('file.txt','a+') as f:
        data = input("Enter data for the file : ")
        count+=1
        count = str(count)
        f.write(count)
        count = int(count)
        f.write(". ")
        f.write(data)
        f.write('\n')

        ch = input("To Continue..click Y : ")
        if ch!="y":
            break


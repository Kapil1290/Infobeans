
with open('file.txt','r') as f:
    data = f.read()
    count = 0
    lim = 0
    while lim < len(data):
        f.seek(lim)
        if f.read(1)!=" ":
            count+=1
        lim+=1
    print(count)
   
with open('notes.txt','w+') as f:
    f.write("hello hii bye\n")
    f.write("hee from this side.\n")
    f.write("kapil is a grounded guy\n")
    f.write("with honesty and its a pleasure\n")
    f.write("hello from my side\n")
 
    
with open('notes.txt','r+') as f:
    line = f.readline()
    f.seek(0)
    while line != "":
        line = f.readline()
        print(line)


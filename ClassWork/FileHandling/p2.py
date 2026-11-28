
# try:
#     f = open('file.txt','w')
#     f.write("hello")
#     print("done")
# except OSError as e:
#     print(e)

f = open('C:/Users/Lenovo/OneDrive/Documents/Infobeans/ClassWork/FileHandling/hello.txt','r')
# d = f.read(1)
d = f.readline()
print(d)
f.seek(8)
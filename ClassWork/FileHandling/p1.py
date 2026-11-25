f = None
try:
    f = open("C:/Users/Lenovo/OneDrive/Documents/Infobeans/ClassWork/FileHandling/hello.txt", "a")
    f.write("hello2")
except OSError as e:
    print(e)
finally:
    if f is not None:
        f.close()
print(f.closed)




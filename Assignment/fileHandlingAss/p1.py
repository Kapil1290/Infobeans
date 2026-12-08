
text = "Hello World"
def write_data():
    try:
        with open('file.txt','r+') as f:
            f.write(text)
            print("done")
    except OSError as e:
        print(e)

def read_data():
    try:
        with open('file.txt','r+') as f:
            print("Before update------")
            data = f.read()
            print(f.read())
            data = data.replace("Hello","hi")
            print(data)
            with open('file.txt','w') as f:
                f.write(data)
                print(f.read())
                
    except OSError as e:
        print(e)

if __name__=="__main__":
    write_data()
    read_data()



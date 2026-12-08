with open('file.txt','r') as f:
    data = f.read()
    with open('notes.txt','w') as f:
        f.write(data)
str1 = "bgaaag"
lenght = 0
s = ""
for i in range(0, len(str1)):
    for j in range(0, len(str1)+1):
        tem = str1[i:j]
        if tem == tem[::-1] and lenght<len(tem):
            s = tem[::-1]
            lenght = len(tem)
print(s)
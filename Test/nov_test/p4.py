str1 = "aaabbbhvvvgg"
count = 1
s = str1[0]
ans = []

for i in range(1,len(str1)):
    if s == str1[i]:
        count+=1

    if s != str1[i]:
        ans.append(s)
        ans.append(str(count))
        count = 1
        s = str1[i]

ans.append(s)
ans.append(str(count))
ans = "".join(ans)
print(ans)
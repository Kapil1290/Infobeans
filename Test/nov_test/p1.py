str1 = "abcabcsx"
str1 = list(str1)
i = 0
j=0
lenght = 0
ans = []

while(j<len(str1)):
    if str1[j] not in ans:
        ans.append(str1[j])
        j+=1
    else:
        while str1[j] in ans:
            ans.pop(0)
            i+=1
        
        ans.append(str1[j])
        j+=1

    lenght = max(lenght, len(ans))
            
print(lenght)

# print(f"Longest substring with length {lenght} with string {tem}")


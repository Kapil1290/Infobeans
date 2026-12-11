
arr = [0,0,0,0,0,0,1]

i = 0
j = len(arr)-1

while i<j:
    
    if arr[j]!=0 and arr[i]==0:
        arr[j],arr[i] = arr[i],arr[j]
        i+=1
        j-=1
    if arr[j]==0:
        j-=1
    if arr[i]!=0:
        i+=1

print(arr)

arr = [23,33,1,2,20,0,0]

for i in range(0,len(arr)):
    for j in range(i,len(arr)):
        if arr[i]>arr[j]:
            arr[i],arr[j] = arr[j],arr[i]
print(arr)



# complexity --> O(n)2
arr = [22,3,5,1,20]

for i in range(0, len(arr)):
    min = i
    j = i+1
    while j<len(arr):
        if arr[min]>arr[j]:
            min = j
        j+=1
    arr[min],arr[i] = arr[i],arr[min]

print(arr)
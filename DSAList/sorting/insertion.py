arr = [23,33,1,2,20,0,0]

for i in range(1, len(arr)):
    min = i
    j = i-1
    while j>-1 and arr[min]>arr[i]:
        arr[min] = arr[i]
        j-=1
    arr[j+1] = arr[min]
print(arr)
arr = [12,22,3,5,3,4]

tem = arr[0]
for i in range(1,len(arr)):
    arr[i-1] = arr[i]
arr[len(arr)-1] = tem
print(arr)
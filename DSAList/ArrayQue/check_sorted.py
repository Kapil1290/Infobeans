arr = [12,22,33,44,56]


for i in range(0,len(arr)-1):
    if arr[i]<arr[i+1]:
        continue
    else:
        print("not sorted ")
        break
else:
    print("sorted")
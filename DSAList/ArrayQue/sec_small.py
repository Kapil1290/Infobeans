arr = [23,33,4,55,3,12]

fnum = arr[0]
snum = float('inf')
for i in range(1,len(arr)):
    if fnum>arr[i]:
        snum = fnum
        fnum = arr[i]
    if fnum<arr[i]<snum:
        snum = arr[i]
        print("hell")
    
print(snum) if snum!=float('inf') else print("No element present")
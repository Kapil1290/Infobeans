arr = []
try:
    fnum = arr[0]
except IndexError as e:
    print(e)
snum = float('inf')
for i in range(1,len(arr)):
    if fnum<arr[i] and arr[i]<snum:
        snum = arr[i]
        print("hell")
    if fnum>arr[i]:
        snum = fnum
        fnum = arr[i]
print(snum) if snum!=float('inf') else print("No element present")
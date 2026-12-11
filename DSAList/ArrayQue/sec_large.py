arr = [10,80,30,45,45,22,4,11,56,10]
sec = float('-inf')
fir = float('-inf')


# complexity - O(n)
for i in range(0,len(arr)):
    if arr[i]>fir:
        sec = fir
        fir = arr[i]
    if fir>arr[i]>sec:
        sec = arr[i]

print(f"Second large value is: {sec}")
def divide(arr, start, end):
    if start<end:
        
        mid = start+(end-start)//2

        # left part 
        divide(arr, start, mid)

        # right part
        divide(arr, mid+1, end)
        merge(arr,start, mid, end)

ar = []
def merge(arr, start, mid, end):
    i = start
    j = mid+1
    while i<len(arr) and j<len(arr):
        if arr[i]<arr[j]:
            ar.append(arr[i])
            i+=1
        else:
            ar.append(arr[j])
            j+=1

    while i<len(arr):
        ar.append(arr[i])
        i+=1

    while j<len(arr):
        ar.append(arr[j])
        j+=1
    
    for x in range(0,len(ar)):
        arr[x+i] = ar[x]

arr = [23,33,21,1,2,4]
divide(arr,0,len(arr)-1)
print(arr)
def divide(arr, start, end):
    if start<end:
        
        mid = start+(end-start)//2

        # left part 
        divide(arr, start, mid)

        # right part
        divide(arr, mid+1, end)
        merge(arr,start, mid, end)


def merge(arr, start, mid, end):
    ar = []
    i = start
    j = mid+1
    while i<=mid and j<=end:
        if arr[i]<=arr[j]:
            ar.append(arr[i])
            i+=1
        else:
            ar.append(arr[j])
            j+=1

    while i<=mid:
        ar.append(arr[i])
        i+=1

    while j<=end:
        ar.append(arr[j])
        j+=1
    
    for x in range(0,len(ar)):
        arr[x+start] = ar[x]

arr = [23,33,21,1,2,4]
divide(arr,0,len(arr)-1)
print(arr)
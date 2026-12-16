

def merge_sort(arr, start, end):
    if start==end:
        return 0
    
    mid = start+(end-start)//2

    merge_sort(arr, start, mid)

    merge_sort(arr, mid+1, end)

    merge(arr,start, mid, end)


def merge(arr, start, mid, end):
    tem = []
    i = start
    j = mid + 1

    while i<=mid and j<=end:
        if arr[i]<arr[j]:
            tem.append(arr[i])
            i+=1
        else:
            tem.append(arr[j])
            j+=1

    while i<=mid:
        tem.append(arr[i])
        i+=1

    while j<=end:
        tem.append(arr[j])
        j+=1

    for i in range(0,len(tem)):
        arr[i+start] = tem[i]

arr = [23,33,4,1,22,0]
merge_sort(arr,0,5)

print(arr)
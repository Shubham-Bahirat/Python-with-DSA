def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = []
    right = []
    for i in range(len(arr)-1):
        if arr[i] < pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quick_sort(left) + [pivot] + quick_sort(right)

# arr = [8,3,2,9,1,4]
# print(quick_sort(arr))



def quick_sort2(arr, low, high):
    if low < high:
        part = partition(arr, low, high)
        quick_sort2(arr, low, part-1)
        quick_sort2(arr, part+1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

arr = [8,1,12,50,6,2]
quick_sort2(arr, 0, len(arr)-1)
print(arr)
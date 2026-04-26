def check_arr_sorted(arr):
    for m in range(len(arr)-1):
        if arr[m] > arr[m+1]:
            return False
    return True


print(check_arr_sorted([5,20,35,85]))
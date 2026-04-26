
def second_large(arr):
    max_ele = arr[0]
    sec_max = arr[0]
    for i in range(len(arr)):
        if max_ele < arr[i]:
            max_ele = arr[i]
        else:
            sec_max = max_ele
    return sec_max

print(second_large([20,5,10,12,9,85]))


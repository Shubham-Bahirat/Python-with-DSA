
def laargest_ele(arr):
    max = arr[0]
    for i in range(len(arr)):
        if arr[i] > max:
            max = arr[i]
    return max

print(laargest_ele([20,5,10,12,9,85]))



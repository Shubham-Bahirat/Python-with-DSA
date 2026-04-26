
# def remove_duplicate(arr):
#     if len(arr) == 1:
#         return 1
#     i  = 0 
#     j = i+1
#     while j < len(arr):
#         if arr[j] != arr[i]:
#             i += 1
#             arr[i], arr[j] = arr[j], arr[i]
#         j += 1
#     return arr
# arr = [1,4,5,10,25,15,25]
# print(remove_duplicate(arr))


def remove_dupli(arr):
    uni_arr = []
    for i in range(len(arr)):
        if arr[i] not in uni_arr:
            uni_arr.append(arr[i])
    return uni_arr

print(remove_dupli([10,5,8,10,5,8,15]))
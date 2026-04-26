def rotate_arr_right(arr):
    print(f'ORG {arr}')
    arr.insert(0, arr[-1])
    arr.pop(-1)
    print(f'RESULT {arr}')

def rotate_arr_left(arr):
    print(f'ORG {arr}')
    arr.insert(len(arr), arr[0])
    arr.pop(0)
    print(f'RESULT {arr}')

rotate_arr_left([1,2,3])
#rotate_arr_right([1,2,3])




# def reverse_string(str, left , right): # user decide 
def reverse_str(str, left, right):
    if left >= right:
        return True
    if str[left] != str[right]:
        return False
    
    return reverse_str(str, left+1, right-1)

print(reverse_str('shs', 0, 2))
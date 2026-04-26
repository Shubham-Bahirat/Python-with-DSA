# print numbers in decnding orders
def func(x, m):
    if m == 0:
        return 
    print(x-1)
    func(x , m-1)

# func(4, 3)

# print numbers accending order
def func2(m):
    if m == 0:
        return 
    func2(m-1)
    print(m)

# func2(3)

# sum of numbers
def func3(m):
    if m == 1:
        return 1
    return m + func3(m-1)

# print(func3(5))

# factorial of number
def func4(n):
    if n == 0 or n == 1:
        return 1
    return n * func4(n - 1)

print(func4(4))
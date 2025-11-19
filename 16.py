#Filter Even No
def fun(a):
    return True if (isinstance(a, int) and a % 2 == 0) else False
sequence = [1, 2, 3.5, 4, 6.0, 7, 8, 9.2, 10]
filtered = list(filter(fun, sequence))
print(filtered)

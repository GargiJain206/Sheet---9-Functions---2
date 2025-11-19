#Filter Even No with lambda fucntion.
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
ans = list(filter(lambda x: x % 2 == 0, arr))
print(ans)

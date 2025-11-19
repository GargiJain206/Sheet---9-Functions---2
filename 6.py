 #What is Error in this code and how can we correct this code?
def test():
    lang = "Python"
print(lang)
test()
print(lang)

Correct code :
def test():
    global lang
    lang = "Python"
    print(lang)
test()
print(lang)



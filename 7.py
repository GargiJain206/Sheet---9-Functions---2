 #What is Error in this code and how can we correct this code?
name ="Suyash"
print(name)
def fun():
print(name)
name ="Chaudhary"
lang = "Python"
print(lang)
fun()
print(name)

Correct code:
name ="Suyash"
print(name)
def fun():
    global name   # tells Python to use global variable
    print(name)
    name ="Chaudhary"
    lang = "Python"
    print(lang)
xfun()
print(name)


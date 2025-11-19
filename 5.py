#What is the output of this code and tell a variable “lang “ and “name” is in local or global scope?
name ="Gargi"
def test():
print(name)
lang = "Python"
print(lang)
test()
print(name)

Output :
Gargi
Python

name : Global variable
lang : Local variable


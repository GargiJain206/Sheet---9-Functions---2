#What is the output of this code?
name ="Gargi"
print(name)
def test():
  global name
print(name)
name ="Jain"
print(name)
test()
print(name)

Output :
Gargi
Gargi
Jain
Jain
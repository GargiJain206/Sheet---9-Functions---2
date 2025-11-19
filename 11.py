 #What is the output of this code?
def fun1():
   name ="Gargi"
   def fun2():
     nonlocal name
     name ="Jain"
   fun2()
   print(name)
fun1()

Output : 
Jain
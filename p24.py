class test:
 def welcome(self):
  print("welcome to oopl")
t=test()#object creation
t.welcome()#method call
class add:
 def sum(self,x,y):
  print("sum=",x+y)
p=add()
a=eval(input("Enter first number  "))
b=eval(input("Enter second number "))
p.sum(a,b)
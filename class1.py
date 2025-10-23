class Rectangle:
 def setvalue(s,l,b):
  s.l=l
  s.b=b
 def area(s):
  return(s.l*s.b)
#Now test class
r=Rectangle()#creation of object
L=eval(input("Enter length of rectangle : "))
B=eval(input("Enter breadth of rectangle : "))
r.setvalue(L,B)#method name
a=r.area()
print("Area of rectangle=",a)


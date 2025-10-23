#program to find sum of two number using user define function

def add(x,y):
  return(x+y)
def sub(x,y):
   return(x-y)
def mul(x,y):
  return(x*y)
def div(x,y):
  return(x/y)
a=int(input("Enter first number :  "))
oper=input("Enter the operater : ")
b=int(input("Enter second number :  "))

if oper=="+":
 print("sum=",add(a,b))
if oper=="-":
 print("sub=",sub(a,b))
if oper=="*":
 print("mul=",mul(a,b))
if oper=="/":
 print("Div=",div(a,b))
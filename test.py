#this program test the module
import module
a=int(input("Enter first number : "))
b=int(input("Enter second number : "))
s=module.add(a,b)#function call
g=module.greatest(a,b)
print("Sum=",s)
print("Greatest=",g)
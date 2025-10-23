# WAP program to find area and parimeter of retangle
def area(l,b):
 return(l*b)
def pari(l,b):
 return(2*(l+b))
a=eval(input("Enter the length : "))
b=eval(input("Enter the width : "))
print("Area=",area(a,b))
print("Parameter=",pari(a,b))
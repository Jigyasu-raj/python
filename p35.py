try:#exception handling
 a=eval(input("Enter first number   "))
 b=eval(input("Enter second number   "))
 c=a/b
 print("Division=",c)
except ZeroDivisionError:
 print("It is not possible ")
except NameError:
 print("Number to dalo ye kye hai ")
finally:
 print("python wale pagal hai")
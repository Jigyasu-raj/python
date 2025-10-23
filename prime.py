#program to check is a number prime or not.
n=int(input("Enter the number "))
count=0
i=1
for i in range (1,n+1):
    if n%i==0:
        count=count+1  
            
if count==2:
    print("Prime number")
else:
    print("not prime number")
create a list and display it's elements
list1=['c','c++','python','java']
print(list1,type(list1))
print("List of languages ")
for i in list1:
 print(i)
#How to create list by taking input from user
list1=list()
n=int(input("How many names you want to store? "))
print("Enter",n,"names ")
i=0
while i<n:
 name=input()
 list1.insert(i,name)#list stored in run time
 i+=1
print("List of my friend ")
for name in list1:
 print(name)
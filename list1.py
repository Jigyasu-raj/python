'''WAP to store five number in a list and display number in ascending or descending order.'''
list=[45,89,23,48,25]
print("Elements of list before sorting ")
print(list)
list.sort()#it is used for sort list 
print("Elements in ascending order ")
print(list)
list.reverse()#it is used for reversed list 
print("Elements in descending order")
print(list)
print("Length=",len(list))#it is used to find length of list 
print("maximum value=",max(list))#it is used to find maximum value of list 
print("Minimum value=",min(list))#it is used to find minimum value of list
print("sum=",sum(list))

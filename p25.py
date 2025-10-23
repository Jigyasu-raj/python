class test:
 i=1000#static variable
 def m1(self):
  print(test.i)
t=test()
t.m1()
print(test.i)#call static variable
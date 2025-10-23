class parent:#polymorism
 def m1(self):
  print(" m1 is from parent class ")
class child(parent):
 def m1(self):
  print("m1 is from child class")
c=child()
c.m1()

#Non static variable/instance variable
class employee:
 def setvalue(self,eid,ename,esal):
  self.eid=eid#non static variable
  self.ename=ename
  self.esal=esal
 def getvalue(self):
  print("Empolyee id=",self.eid)
  print("Empolyee name=",self.ename)
  print("Empolyee salary=",self.esal)
Emp=employee()#object creation
id=int(input(" Enter empolyee id    "))
name=input("Enter empolyee name  ")
salary=input("Enter empolyee salary  ")
Emp.setvalue(id,name,salary)
Emp.getvalue()

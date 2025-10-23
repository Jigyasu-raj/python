#this is a based simple calculater
from tkinter import *
win=Tk()
win.geometry('600x300')#Gui size
win.title('simple calculater')
#Function
def add():
 x=int(n1.get())
 y=int(n2.get())
 res=x+y
 lblres.config(text=str(x)+'+'+str(y)+'='+str(res))
def sub():
 x=int(n1.get())
 y=int(n2.get())
 res=x-y
 lblres.config(text=str(x)+'-'+str(y)+'='+str(res))
def mult():
 x=int(n1.get())
 y=int(n2.get())
 res=x*y
 lblres.config(text=str(x)+'*'+str(y)+'='+str(res))
def div():
 x=int(n1.get())
 y=int(n2.get())
 res=x/y
 lblres.config(text=str(x)+'/'+str(y)+'='+str(res))#show result 
#Label
lbln1=Label(win,text='Enter First no',fg='blue',font=('Arial',20))
lbln1.place(x=50,y=50)
lbln2=Label(win,text='Enter Second no',fg='blue',font=('Arial',20))
lbln2.place(x=50,y=100)
lblres=Label(win,text='Result',fg='blue',font=('Arial',20))
lblres.place(x=50,y=150)#decide place
#Entry
n1=StringVar()
entn1=Entry(win,bg='red',fg='white',font=('Arial',20),textvariable=n1,bd=5)
entn1.place(x=250,y=50)
n2=StringVar()
entn2=Entry(win,bg='red',fg='white',font=('Arial',20),textvariable=n2,bd=5)
entn2.place(x=260,y=100)
#Button
btnadd=Button(win,fg='blue',font=('Arial',15),text='Add',bd=10,command=add)
btnadd.place(x=50,y=200)
btnsub=Button(win,fg='blue',font=('Arial',15),text='Sub',bd=10,command=sub)
btnsub.place(x=150,y=200)
btnmult=Button(win,fg='blue',font=('Arial',15),text='mult',bd=10,command=mult)
btnmult.place(x=250,y=200)
btndiv=Button(win,fg='blue',font=('Arial',15),text='Div',bd=10,command=div)
btndiv.place(x=350,y=200)



win.mainloop()#inbuilt function

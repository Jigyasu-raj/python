u=eval(input("Enter the unite of electriv bill "))
if u>=1 and u<=150:
 print("Charge per unite = ",u*2.40)
elif u>=151 and u<=300:
 print("Charge per unite = ",(150*2.40)+((u-150)*3.00)) 
else:
 print("Charge per unite=",(150*2.40)+(150*3.00)+(u-300)*3.20)
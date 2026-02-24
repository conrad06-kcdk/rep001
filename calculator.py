def calc():
num1= float(input("enter the first number"))
op=input("enter operator: (+,-,/,*)")
num2= float(input("enter second number"))
if op =="+":
   print(num1 + num2) 
elif op =="-":
   print(num1 - num2)
elif op =="/":
   print(num1/num2)
elif op =="*":
   print(num1*num2)
else:
   print("invalid input")
calc()    
  



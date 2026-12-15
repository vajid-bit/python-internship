num1=int(input("enter the number :"))
num2=int(input("enter the number :"))
operator=input("enter the operation to perform +,-,*,/ :")
if operator=="+":
  print("result:",num1+num2)
elif operator=="-":
  print("result:",num1-num2)
elif operator=="*":
  print("result:",num1*num2)
elif operator=="/":
  if num2 !=0:
    print("result:",num1/num2)
  elif num2==0:
    print("ERROR : The number can't divisible by zero")

else:
  print("Sorry enter the valid operator")
sub1=float(input("enter the sub 1 marks:"))
sub2=float(input("enter the sub 2 marks:"))
sub3=float(input("enter the sub 3 marks:"))
sub4=float(input("enter the sub 4 marks:"))
sub5=float(input("enter the sub 5 marks:"))

if any(mark < 0 or mark >=101 for mark in [sub1,sub2,sub3,sub4,sub5,]):
  print("\nINVALID MARKS !!!")
  print("\nenter the marks inside the range of 0 to 100")
else:
  total=sub1+sub2+sub3+sub4+sub5
  percentage=total /5
  print("\ntotal marks gained by a student :", total,"/500")
  print("total percentage of student %:",percentage,"%")
  if percentage>=90:
    grade ="A"
  elif percentage>=75<90:
    grade ="B"
  elif percentage>=60<75:
    grade ="C"
  elif percentage>=35<60:
    grade ="D"
  else:
    grade ="FAIL"
  print("Grade=",grade)

name=input("enter the name of the student:")
USN=input("enter the USN:")
Course1=float(input("enter the marks in course1:"))
Course2=float(input("enter the marks in course2:"))
Course3=float(input("enter the marks in course3:"))
total=Course1+Course2+Course3
avg=total/3
print("Student details:")
print("Name           :",name  )
print("USN            :",USN)
print("Totalmarks     :",total)
print("Average marks  :",avg)
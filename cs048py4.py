num1=int(input("Enter the integer value : "))
num2=float(input("Enter the float value : "))
text=str(input("Enter the string        : "))
bool_value=bool(input("Enter the Boolean value : "))
sum=num1+num2
sub=num1-num2
a=len(text)
b=bool_value>0
print("Sum of "+str(num1)+" and "+str(num2)+" = ",sum,type(sum))
print("Sub of "+str(num1)+" and "+str(num2)+" = ",sub,type(sub))
print("The length of the given text "+str(text)+" is",a,type(a))
print("The boolean value of "+str(bool_value)+" is",b,type(b))
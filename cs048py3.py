num1=float(input("Enter the value for Num1="))
num2=float(input("Enter the value for Num2="))
sum=num1+num2
multi=num1*num2
div=num1/num2
floordiv=num1//num2
mod=num1%num2
exp=num1**num2
print("\n $$ Arithmetic Operation $$")

print("\nAddition of "+str(num1)+" and "+str(num2)+"      =",sum)
print("Multiplication of "+str(num1)+" and "+str(num2)+" =",multi)
print("Division of "+str(num1)+" and "+str(num2)+"       =","%.2f"%div)
print("Floor division of "+str(num1)+" and "+str(num2)+" =",floordiv)
print("Modulus of "+str(num1)+" and "+str(num2)+"        =",mod)
print("Exponation of "+str(num1)+" and "+str(num2)+"     = ",exp)
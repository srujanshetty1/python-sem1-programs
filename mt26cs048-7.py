def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
num=int(input("Enter the number to find factorial :"))
print('factorial=',factorial(num))

def si_in(p,t,r):
    si=p*t*r/100
    return si
p==int(input("Enter the principle amount:"))
t=int(input("Enter the time period :"))
r=int(input("Enter the rate of intrest in % :"))
result=simple
print("simple intrest=",si_in(p,t,r))



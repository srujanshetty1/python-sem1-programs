while True:
    print("***---MENU---***")
    print("1.Check even or odd")
    print("2.Largest of 3 numbers")
    print("3.Multiplication table of number")
    print("4.All prime numbers with in a given range")
    
    choice=int(input("Enter the choice :"))
    
    if choice==1:
        num=int(input("Enter the number to check even or odd :"))
        if(num%2==0):
            print(f"The given number {num} is Even")
        else:
            print(f"The given number {num} is Odd")
            
    elif choice==2:
        a=float(input("Enter the number for a to check largest of 3 :"))
        b=float(input("Enter the number for b to check largest of 3 :"))
        c=float(input("Enter the number for c to check largest of 3 :"))
        if(a>b and a>c):
            print(f"The given number a:{a} is largest ")
        elif(b>a and b>c):
            print(f"The given number b:{b} is largest ")
        else:
            print(f"The given number c:{c} is largest ")
    
    elif choice==3:
        n=int(input("Enter the number for multiplication :"))
        multi=1
        for i in range(1,11):
            multi=n*1
        print(f"{n} x {i} = {n * i}")
        
    elif choice==4:
        start=int(input("Enter the starting number :"))
        end=int(input("Enter the ending number :"))
        for num  in range(start,end +1):
            for i in range (2,num):
                num%i==0
                break
            else:
                print(num)
    
    else:
        print("Exiting the loop")
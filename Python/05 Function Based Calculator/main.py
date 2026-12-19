def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

while True:
    print("""================================
       PYTHON CALCULATOR
================================

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit
          """)
    
    ch=int(input("Enter your Choice(1-5):"))
    
    if ch==1:
        a=int(input("Enter 1st numbers to add :"))
        b=int(input("Enter 2nd numbers to add :"))
        print(f"Addition : of {a} + {b} = {add(a,b)}")
        
    elif ch==2:
            a=int(input("Enter 1st numbers to subtract :"))
            b=int(input("Enter 2nd numbers to subtract :"))
            print(f"Subtraction : of {a} - {b} = {sub(a,b)}")
            
    elif ch==3:
            a=int(input("Enter 1st numbers to multiply :"))
            b=int(input("Enter 2nd numbers to multiply :"))
            print(f"Multiplication : of {a} * {b} = {mul(a,b)}")
            
    elif ch==4:
            a=int(input("Enter 1st numbers to divide :"))
            b=int(input("Enter 2nd numbers to divide :"))
            if b==0:
                print("Cannot divide by zero")
            else:
                print(f"Division : of {a} / {b} = {div(a,b)}")
    
    elif ch==5:
        print("Thank You for Using")
        break

    else:
        print("Please select between 1-5")
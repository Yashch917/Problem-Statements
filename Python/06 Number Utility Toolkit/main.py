import ntools as nt
while True:
    print("""=====================================
       NUMBER UTILITY TOOLKIT
=====================================

1. Square of a Number
2. Cube of a Number
3. Square Root
4. Factorial
5. Generate Random Number
6. Exit
          """)
    ch=int(input("Enter Your Choice(1-6) :"))
    if ch==1:
        n=int(input("Enter a number to find Square :"))
        print(f"Square of {n} = {nt.sq(n)}")
        
    elif ch==2:
            n=int(input("Enter a number to find Cube :"))
            print(f"Cube of {n} = {nt.cube(n)}")
            
    elif ch==3:
            n=int(input("Enter a number to find Square root :"))
            if n<0:
                print("Cant accept negative numbers")
            else:
                print(f"Square root of {n} = {nt.sqr(n)}")
            
    elif ch==4:
            n=int(input("Enter a number to find Factorial :"))
            if n<0:
                print("Cant accept negative numbers")
            else:
                print(f"Factorial of {n} = {nt.fact(n)}")
            
    elif ch==5:
            print(f"Random number : {nt.rand()}")
    
    elif ch==6:
        print("Thank u for Using")
        break
    
    else:
        print("Please select between 1-6")
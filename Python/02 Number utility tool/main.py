while True:
    n=int(input("Enter a Number: "))

    print("=============================")
    print("Number Utility Tool")
    print("=============================")

    print(f"\nNumber: {n}")
    if n>0:
        print("Type: Positive")
    elif n<0:
        print("Type: Negative")
    else:
        print("Type: Zero")

    if (n%2==0):
        print("Even/Odd: Even")
    else:
        print("Even/Odd: Odd")

    print("\nMultiplication Table:")
    for i in range (1,11):
        print(f"{n} x {i} = {n*i}")

    sum=0
    if n>0:
        for i in range (1,n+1):
            sum+=i
        print(f"Sum from 1 to {n}: {sum}")
    elif n<0:
        for i in range (-1,n-1,-1):
            sum+=i
        print(f"Sum from 1 to {n}: {sum}")
    else:
        print("Sum: 0")

    op=input("Want to try another Number?(yes/no): ")
    if op=="no":
        print("Thank you for Using the tool")
        break
    elif op=="yes":
        continue
    else:
        print("Wrong Input")
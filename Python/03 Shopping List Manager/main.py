ls=[]
while True:
    print("""================================
    SHOPPING LIST MANAGER
================================

1. Add Item
2. View Shopping List
3. Search Item
4. Remove Item
5. Exit
""")
    
    ch=int(input("Enter your Choice(1-5): "))
    
    if ch==1:
        add=input("Enter item name to add: ")
        if add not in ls:
            ls.append(add)
            print(f"{add} added successfully!")
        else:
            print(f"{add} already exists")
        
    elif ch==2:
        if len(ls)==0:
            print("Shopping List is empty!!")
        else:
            print("=======Shopping List======")
            for i in range(len(ls)):
                print(f"{i+1}. {ls[i]}")

            print(f"Total Items: {len(ls)}")
            
    elif ch==3:
        srch=input("Enter item name to search: ")
        if srch in ls:
            print(f"{srch} FOUND")
        else:
            print(f"{srch} Not Found")
            
    elif ch==4:
        rem=input("Enter item name: ")
        if rem in ls:
            ls.remove(rem)
            print(f"{rem} removed successfully!")
        else:
            print(f"{rem} not found")
        
    elif ch==5:
            print("Thank You for using")
            break
    
    else:
        print("try Again")
            
        
    
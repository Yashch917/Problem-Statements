print('Student Performance Analyzer')
name=input("Enter Student Name: ")
ns=int(input("Enter Number of Subjects: "))
total=0
results=[]
while ns<=0 or ns>6:
    print("Invalid Number of Subjects! Please enter a number between 1 and 6")
    ns=int(input("Enter Number of Subjects: "))
for i in range(ns):
    subject=input("Enter Subject Name: ")
    marks=int(input(f"Enter Marks for {subject}: "))
    while marks<0 or marks>100:
        print("Invalid Marks! Please enter marks between 0 and 100")
        marks=int(input(f"Enter Marks for {subject}: "))

    total+=marks
    results.append((subject,marks))

print("======================================================================")
print(f"Student Name: {name}")
print(f"Number of Subjects: {ns}")

for subject,marks in results:
    print(f"{subject} : {marks}")
    
print(f"Total Marks: {total}/{ns*100}")
print(f"Average Marks: {total/ns}")
print(f"Percentage: {(total/(ns*100))*100}%")

print(f"Lowest Marks: {min(marks for subject, marks in results)}")
print(f"Highest Marks: {max(marks for subject, marks in results)}")
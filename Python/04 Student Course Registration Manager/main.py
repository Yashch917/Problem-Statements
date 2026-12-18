student={}
course=set()
while True:
    print("""=====================================
    STUDENT COURSE REGISTRATION
=====================================

1. Register Student
2. View All Students
3. Search Student
4. Update Student Course
5. Remove Student
6. View All Available Courses
7. Exit
          """)

    ch=int(input("Enter Your Choice(1-7) :"))
    if ch==1:
        sname=input("Enter Student Name :")
        cname=input("Enter Course Name :")
        if sname in student:
            print(f"{sname} has already enrolled in {student[sname]}")
        else:
            student[sname]=cname
            course.add(cname)
    
    elif ch==2:
        if len(student)==0:
            print("No Students registered yet")
        else:
            for i in student:
                print(f"{i} : {student[i]}")
            print(f"Total students:{len(student)}")
    
    elif ch==3:
        srch=input("Enter a Student Name for Search :")
        if srch in student:
            print(f"Student {srch} exists and is enrolled in {student[srch]}")
        else:
            print(f"{srch} does not exist")
    
    elif ch==4:
        up=input("Enter the Student name to update :")
        if up in student:
            print(f"{up} is enrolled in {student[up]}")
            cr=input("Enter new course :")
            student[up]=cr
            course.add(cr)

            print("Updated Successfully")
        else:
            print(f"{up} does not exists")
            
    elif ch==5:
        rm=input("Enter a student name to remove :")
        if rm in student:
            del student[rm]
            print(f"Student {rm} removed successfully")
        else:
            print(f"Student {rm} does not exists")
    
    elif ch == 6:
        if len(course) == 0:
          print("No courses available")
        else:
            print("All courses available:")
            for i in course:
                print(i)
    
    elif ch==7:
        print("Thank you for using")
        break
        
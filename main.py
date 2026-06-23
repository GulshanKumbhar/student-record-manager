students = []   
while True:
    try:
        print()
        print("==========Student Record Manager==========")
        print("1. Add Student Record")
        print("2. View Student Record")
        print("3. Total Student")
        print("4. Exit")
            
        print()
        user_choice = int(input("Enter your choice :- "))
        if(user_choice == 1):
            name = input("Enter Student name :- ")
            marks = float(input("Enter Student marks :- "))

            if marks >=90:
                grade = "A"
            elif marks >= 75 :
                grade = "B"
            elif marks >= 50:
                grade = "C"
            else :
                grade = "Fail"
                
            student = {
                "Name": name,
                "Marks" : marks,
                "Grade" : grade
                }
            students.append(student)
            print("Student record added succesfully...")
                
        elif(user_choice == 2):
            if(len(students)) == 0:
                print("No student record found")

            else:
                for student in students:
                    print(f"Name :- {student['Name']}")
                    print(f"Marks :- {student['Marks']}")
                    print(f"Grade :- {student['Grade']}")
                    print()
                    
        elif(user_choice == 3):
            print("Total Students :- ",len(students))
            
        elif(user_choice == 4):
            print("Exit!")
            print("Thank You for using Student Record Manager!")
            break

        else:
            print("Invalid Choice. Choose Number Between (1-4)")
    
    except ValueError:
        print("Enter a Valid Choice")
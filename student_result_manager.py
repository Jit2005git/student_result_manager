student={}

while True:
    print("\n----STUDENT MANAGER APP----")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    #Add student 
    if choice =='1' :
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student[name]= marks
        print(f"{name} Successfully Added!")
    elif choice == "2":
        if not student:
            print("No student found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    elif choice == "3":
        name = input ("Enter student name: ")

        if name in student:
            marks = student[name]
            

            if marks>=40:
                print("PASS")
                if marks>=90:
                    print("Grade: A")
                elif marks>=80:
                    print("Grade: B")
                elif marks>=70:
                    print("Grade: C")
                elif marks>=60:
                    print("Grade: D")
                    



            else:
                print("FAIL")

    elif choice =="4":
        print("Existing....")
        break

    else:
        print("In-valid choice! Please try again.")
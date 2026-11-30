from student import add_student, view_students, search_student, update_student, delete_student

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        department = input("Enter department: ")
        email = input("Enter email: ")

        add_student(name, age, department, email)

    elif choice == "2":
        view_students()
    
    elif choice == "3":
        student_id = int(input("Enter Student ID: "))
        search_student(student_id)
    
    elif choice == "4":
        student_id = int(input("Enter Student ID: "))

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        department = input("Enter new department: ")
        email = input("Enter new email: ")

        update_student(student_id, name, age, department, email)

    elif choice == "5":
        student_id = int(input("Enter Student ID to delete: "))

        confirm = input("Are you sure? (yes/no): ")

        if confirm.lower() == "yes":
             delete_student(student_id)
        else:
         print("Deletion cancelled!")

    elif choice == "6":
        print("Thank you!")
        break
    else:
     print("Invalid choice!")



# Student Management System

students = []

while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        marks = float(input("Enter marks: "))

        subjects = ("Python", "SQL", "Web Development")
        skills = {"Python", "SQL", "HTML"}

        student = {
            "name": name,
            "age": age,
            "marks": marks,
            "subjects": subjects,
            "skills": skills
        }

        students.append(student)
        print("Student added successfully!")

        if marks >= 75:
            print("Grade: A")
        elif marks >= 50:
            print("Grade: B")
        else:
            print("Grade: C")

    elif choice == "2":
        for student in students:
            print("\nName:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            print("Subjects:", student["subjects"])
            print("Skills:", student["skills"])

    elif choice == "3":
        search_name = input("Enter student name: ")
        found = False

        for student in students:
            if student["name"].lower() == search_name.lower():
                print("Student Found:", student)
                found = True

        if not found:
            print("Student not found!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

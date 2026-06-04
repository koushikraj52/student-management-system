students = []


def save_students():

    file = open("students.txt", "w")

    for student in students:

        line = (
            student["name"] + "," +
            student["roll"] + "," +
            student["branch"] + "," +
            student["cgpa"] + "\n"
        )

        file.write(line)

    file.close()


def load_students():

    try:

        file = open("students.txt", "r")

        for line in file:

            data = line.strip().split(",")

            if len(data) == 4:

                student = {
                    "name": data[0],
                    "roll": data[1],
                    "branch": data[2],
                    "cgpa": data[3]
                }

                students.append(student)

        file.close()

    except FileNotFoundError:
        pass


load_students()


while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":

        name = input("Enter Name: ")
        roll = input("Enter Roll Number: ")
        branch = input("Enter Branch: ")

        duplicate = False

        for student in students:

            if student["roll"] == roll:

                duplicate = True
                break

        if duplicate:

            print("Error: Roll Number already exists!")

        else:

            while True:

                try:

                    cgpa = float(input("Enter CGPA (0 - 10): "))

                    if 0 <= cgpa <= 10:
                        break

                    else:
                        print("CGPA must be between 0 and 10")

                except ValueError:

                    print("Please enter a valid number")

            student = {
                "name": name,
                "roll": roll,
                "branch": branch,
                "cgpa": str(cgpa)
            }

            students.append(student)

            save_students()

            print("Student Added Successfully!")

    # View Students
    elif choice == "2":

        if len(students) == 0:

            print("No Students Found")

        else:

            for student in students:

                print("\n----------------------")
                print("Name   :", student["name"])
                print("Roll   :", student["roll"])
                print("Branch :", student["branch"])
                print("CGPA   :", student["cgpa"])

    # Search Student
    elif choice == "3":

        roll = input("Enter Roll Number: ")

        found = False

        for student in students:

            if student["roll"] == roll:

                print("\nStudent Found")
                print("----------------------")
                print("Name   :", student["name"])
                print("Roll   :", student["roll"])
                print("Branch :", student["branch"])
                print("CGPA   :", student["cgpa"])

                found = True
                break

        if not found:

            print("Student Not Found")

    # Delete Student
    elif choice == "4":

        roll = input("Enter Roll Number to Delete: ")

        found = False

        for student in students:

            if student["roll"] == roll:

                students.remove(student)

                save_students()

                print("Student Deleted Successfully")

                found = True
                break

        if not found:

            print("Student Not Found")

    # Update Student
    elif choice == "5":

        roll = input("Enter Roll Number: ")

        found = False

        for student in students:

            if student["roll"] == roll:

                student["name"] = input("New Name: ")
                student["branch"] = input("New Branch: ")

                while True:

                    try:

                        cgpa = float(input("New CGPA (0 - 10): "))

                        if 0 <= cgpa <= 10:

                            student["cgpa"] = str(cgpa)
                            break

                        else:

                            print("CGPA must be between 0 and 10")

                    except ValueError:

                        print("Please enter a valid number")

                save_students()

                print("Student Updated Successfully")

                found = True
                break

        if not found:

            print("Student Not Found")

    # Exit
    elif choice == "6":

        print("Goodbye!")
        break

    else:

        print("Invalid Choice")
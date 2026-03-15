students = []

while True:
    print("1.Add student\n2.Delete student\n3.Show student\n4.Update student\n5.Exit")
    choice = input("Choose option: ")
# ADD STUDENT
    if choice == "1":
        student_id = input("ID: ")
        first = input("First Name: ")
        last = input("Last Name: ")
        gmail = input("Gmail: ")
        age = input("Age: ")

        file = open("students.txt", "a")
        file.write(student_id + " " + first + " " + last + " " + gmail + " " + age + "\n")
        file.close()

        print("Student added.")

# DELETE STUDENT
    elif choice == "2":
        student_id = input("Enter ID to delete: ")

        file = open("students.txt", "r")
        lines = file.readlines()
        file.close()

        file = open("students.txt", "w")
        for line in lines:
            if line.strip().split(" ")[0] != student_id:
                file.write(line)
        file.close()

        print("Student deleted if ID existed.")

# SHOW STUDENTS
    elif choice == "3":
        try:
            file = open("students.txt", "r")
            for line in file:
                data = line.strip().split(" ")
                print("\nID:", data[0])
                print("First Name:", data[1])
                print("Last Name:", data[2])
                print("Gmail:", data[3])
                print("Age:", data[4])
            file.close()
        except FileNotFoundError:
            print("No students found.")

# UPDATE STUDENT
    elif choice == "4":
        student_id = input("Enter ID to update: ")

        file = open("students.txt", "r")
        lines = file.readlines()
        file.close()

        file = open("students.txt", "w")
        for line in lines:
            data = line.strip().split(" ")
            if data[0] == student_id:
                first = input("New First Name: ")
                last = input("New Last Name: ")
                gmail = input("New Gmail: ")
                age = input("New Age: ")
                file.write(student_id + " " + first + " " + last + " " + gmail + " " + age + "\n")
            else:
                file.write(line)
        file.close()

        print("Student updated if ID existed.")

# EXIT
    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid choice.")
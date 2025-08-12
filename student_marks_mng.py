# Student Marks Management Program

students = {}


def add_student():
    name = input("Enter the name of the student: ")
    try:
        roll = int(input("Enter the roll number of the student: "))
    except ValueError:
        print("Invalid input. Roll number must be an integer.")
        return

    if roll in students:
        print("Student with this roll number already exists!")
        return

    try:
        num_subjects = int(input("Enter number of subjects: "))
    except ValueError:
        print("Invalid input. Number of subjects must be an integer.")
        return

    marks = {}
    for _ in range(num_subjects):
        subject = input("Enter subject name: ")
        try:
            mark = float(input(f"Enter the marks for {subject}: "))
        except ValueError:
            print("Invalid mark. Must be a number.")
            return
        marks[subject] = mark

    students[roll] = {'name': name, 'marks': marks}
    print("Student added successfully.")


def view_students():
    if not students:
        print("No student records found.")
        return

    print("\nStudent Records:")
    for roll, info in students.items():
        print(f"Roll: {roll}, Name: {info['name']}")
        for subject, mark in info['marks'].items():
            print(f"  {subject}: {mark}")
        print()


def calculate_average():
    try:
        roll = int(input("Enter the roll number of the student: "))
    except ValueError:
        print("Invalid roll number.")
        return

    if roll not in students:
        print("Student not found in records.")
        return

    marks = students[roll]['marks'].values()
    if not marks:
        print("No marks available.")
        return

    average = sum(marks) / len(marks)
    print(f"Average marks of {students[roll]['name']}: {average:.2f}\n")


def search_student():
    try:
        roll = int(input("Enter the roll number: "))
    except ValueError:
        print("Invalid roll number.")
        return

    if roll in students:
        info = students[roll]
        print(f"Name: {info['name']}")
        for subject, mark in info['marks'].items():
            print(f"{subject}: {mark}")
    else:
        print("Student not found.\n")


def update_marks():
    try:
        roll = int(input("Enter the roll number of the student to update: "))
    except ValueError:
        print("Invalid roll number.")
        return

    if roll not in students:
        print("Student record not found.")
        return

    subject = input("Enter the subject to update: ")
    if subject in students[roll]['marks']:
        try:
            new_mark = float(input("Enter new marks: "))
        except ValueError:
            print("Invalid mark. Must be a number.")
            return

        students[roll]['marks'][subject] = new_mark
        print("Marks updated successfully!\n")
    else:
        print("Subject not found!\n")


def delete_student():
    try:
        roll = int(input("Enter the roll number to delete: "))
    except ValueError:
        print("Invalid roll number.")
        return

    if roll in students:
        del students[roll]
        print("Student record deleted.\n")
    else:
        print("Student not found.\n")


def menu():
    while True:
        print("\n=== Student Marks Management System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Calculate Average")
        print("4. Search Student")
        print("5. Update Marks")
        print("6. Delete Student")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice (1-7): "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 7.")
            continue

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            calculate_average()
        elif choice == 4:
            search_student()
        elif choice == 5:
            update_marks()
        elif choice == 6:
            delete_student()
        elif choice == 7:
            print("Exiting System,GoodBye!!!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 7.")


# Start the program
menu()

from manager import StudentManager


def print_menu():
    print("\n" + "=" * 40)
    print("   STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. List Students")
    print("5. Search Student")
    print("6. Exit")


def main():
    manager = StudentManager()

    while True:
        print_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Name: ")
            grade = input("Grade: ")

            manager.add_student(student_id, name, grade)

        elif choice == "2":
            student_id = input("Student ID: ")
            name = input("New Name (Leave blank to skip): ").strip() or None
            grade = input("New Grade (Leave blank to skip): ").strip() or None

            manager.update_student(student_id, name, grade)

        elif choice == "3":
            student_id = input("Student ID: ")

            manager.delete_student(student_id)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            student_id = input("Student ID: ")

            manager.search_student(student_id)

        elif choice == "6":
            print("\nThank you for using Student Management System.")
            break

        else:
            print("\nInvalid Choice! Try Again.")


if __name__ == "__main__":
    main()
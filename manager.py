import json
import os
from student import Student


class StudentManager:
    def __init__(self):
        self.file_name = "data.json"
        self.students = {}
        self.load_data()

    def save_data(self):
        data = [student.to_dict() for student in self.students.values()]
        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists(self.file_name):
            return

        try:
            with open(self.file_name, "r") as file:
                data = json.load(file)

            for item in data:
                student = Student.from_dict(item)
                self.students[student.student_id] = student

        except json.JSONDecodeError:
            self.students = {}

    def add_student(self, student_id, name, grade):
        student_id = student_id.strip().upper()

        if student_id in self.students:
            print("\n❌ Student ID already exists!")
            return

        if student_id == "" or name.strip() == "":
            print("\n❌ Student ID and Name cannot be empty!")
            return

        student = Student(student_id, name.strip(), grade.strip())

        self.students[student_id] = student
        self.save_data()

        print("\n✅ Student added successfully!")

    def update_student(self, student_id, new_name=None, new_grade=None):
        student_id = student_id.strip().upper()

        if student_id not in self.students:
            print("\n❌ Student not found!")
            return

        student = self.students[student_id]

        if new_name:
            student.name = new_name.strip()

        if new_grade:
            student.grade = new_grade.strip()

        self.save_data()

        print("\n✅ Student updated successfully!")

    def delete_student(self, student_id):
        student_id = student_id.strip().upper()

        if student_id not in self.students:
            print("\n❌ Student not found!")
            return

        confirm = input(f"\nAre you sure you want to delete '{student_id}'? (y/n): ")

        if confirm.lower() != "y":
            print("\nDeletion cancelled.")
            return

        del self.students[student_id]

        self.save_data()

        print("\n✅ Student deleted successfully!")

    def search_student(self, student_id):
        student_id = student_id.strip().upper()

        if student_id not in self.students:
            print("\n❌ Student not found!")
            return

        student = self.students[student_id]

        print("\n" + "=" * 45)
        print("STUDENT DETAILS")
        print("=" * 45)
        print(student)
        print("=" * 45)

    def list_students(self):
        if not self.students:
            print("\nNo student records found.")
            return

        print("\n" + "=" * 60)
        print("STUDENT RECORDS")
        print("=" * 60)
        print(f"Total Students : {len(self.students)}")
        print("-" * 60)
        print(f"{'ID':<12}{'NAME':<25}{'GRADE'}")
        print("-" * 60)

        for student in self.students.values():
            print(f"{student.student_id:<12}{student.name:<25}{student.grade}")

        print("=" * 60)
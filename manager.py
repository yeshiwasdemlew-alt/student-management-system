import json
import os
from student import Student


class StudentManager:

    def __init__(self):
        self.students = []
        self.filename = "data/students.json"
        os.makedirs("data", exist_ok=True)
        self.load_students()

    # Load student records
    def load_students(self):
        try:
            with open(self.filename, "r") as file:
                records = json.load(file)

                for record in records:
                    student = Student(
                        record["student_id"],
                        record["name"],
                        record["age"],
                        record["department"]
                    )
                    self.students.append(student)

        except (FileNotFoundError, json.JSONDecodeError):
            self.students = []

    # Save student records
    def save_students(self):
        records = [s.to_dict() for s in self.students]

        with open(self.filename, "w") as file:
            json.dump(records, file, indent=4)

    # Add student
    def add_student(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Student Name: ")

        try:
            age = int(input("Enter Student Age: "))
            if age <= 0:
                print("Age must be positive.")
                return
        except ValueError:
            print("Invalid age!")
            return

        department = input("Enter Department: ")

        student = Student(student_id, name, age, department)
        self.students.append(student)

        self.save_students()
        print("Student added successfully!")

    # View students
    def view_students(self):
        if not self.students:
            print("No student records found!")
            return

        for student in self.students:
            student.display()

    # Search student
    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student Found!")
                student.display()
                return

        print("Student not found!")

    # Update student
    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        for student in self.students:
            if student.student_id == student_id:

                print("1. Update Name")
                print("2. Update Age")
                print("3. Update Department")

                choice = input("Choose an option: ")

                if choice == "1":
                    student.name = input("Enter new name: ")

                elif choice == "2":
                    try:
                        age = int(input("Enter new age: "))
                        if age <= 0:
                            print("Age must be positive.")
                            return
                        student.age = age
                    except ValueError:
                        print("Invalid age!")
                        return

                elif choice == "3":
                    student.department = input("Enter new department: ")

                else:
                    print("Invalid choice!")
                    return

                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found!")

    # Delete student
    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()
                print("Student deleted successfully!")
                return

        print("Student not found!")
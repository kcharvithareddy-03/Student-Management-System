import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List

DATA_FILE = Path("students.json")


@dataclass
class Student:
    student_id: str
    name: str
    age: int
    grade: str

    def to_dict(self) -> dict:
        return asdict(self)
# Load all student records from the JSON file

def load_students() -> List[Student]:
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return [Student(**student) for student in data]


def save_students(students: List[Student]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump([student.to_dict() for student in students], file, indent=4)


def print_menu() -> None:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("0. Exit")


def add_student(students: List[Student]) -> None:
    student_id = input("Enter student ID: ").strip()
    if any(student.student_id == student_id for student in students):
        print("A student with this ID already exists.")
        return

    name = input("Enter student name: ").strip()
    while True:
        age_input = input("Enter age: ").strip()
        try:
            age = int(age_input)
            break
        except ValueError:
            print("Please enter a valid integer age.")

    grade = input("Enter grade: ").strip()

    students.append(Student(student_id=student_id, name=name, age=age, grade=grade))
    save_students(students)
    print("Student added successfully.")


def view_students(students: List[Student]) -> None:
    if not students:
        print("No students found.")
        return

    print("\nStudent List")
    for student in students:
        print(f"ID: {student.student_id} | Name: {student.name} | Age: {student.age} | Grade: {student.grade}")


def search_student(students: List[Student]) -> None:
    query = input("Enter student ID or name to search: ").strip().lower()
    match = [student for student in students if query in student.student_id.lower() or query in student.name.lower()]

    if not match:
        print("No matching student found.")
        return

    for student in match:
        print(f"ID: {student.student_id} | Name: {student.name} | Age: {student.age} | Grade: {student.grade}")


def update_student(students: List[Student]) -> None:
    student_id = input("Enter student ID to update: ").strip()
    student = next((item for item in students if item.student_id == student_id), None)

    if student is None:
        print("Student not found.")
        return

    print(f"Current details: {student.name}, Age {student.age}, Grade {student.grade}")
    new_name = input("Enter new name (press Enter to keep current): ").strip()
    new_grade = input("Enter new grade (press Enter to keep current): ").strip()

    while True:
        age_input = input("Enter new age (press Enter to keep current): ").strip()
        if age_input == "":
            new_age = student.age
            break
        try:
            new_age = int(age_input)
            break
        except ValueError:
            print("Please enter a valid integer age.")

    if new_name:
        student.name = new_name
    if new_grade:
        student.grade = new_grade
    student.age = new_age

    save_students(students)
    print("Student updated successfully.")


def delete_student(students: List[Student]) -> None:
    student_id = input("Enter student ID to delete: ").strip()
    student = next((item for item in students if item.student_id == student_id), None)

    if student is None:
        print("Student not found.")
        return

    students.remove(student)
    save_students(students)
    print("Student deleted successfully.")


def main() -> None:
    students = load_students()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
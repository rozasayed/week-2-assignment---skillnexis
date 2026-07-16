import os
import csv

FILE_NAME = "students.csv"
FIELDS = ["Roll Number", "Name", "Marks"]


def initialize_csv():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(FIELDS)


def load_students():
    students = []
    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students


def save_students(students):
    with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = load_students()
    roll = input("Enter Roll Number: ").strip()

    if any(s["Roll Number"] == roll for s in students):
        print("Error: A student with this Roll Number already exists.")
        return

    name = input("Enter Student Name: ").strip()
    marks = input("Enter Marks: ").strip()

    students.append({"Roll Number": roll, "Name": name, "Marks": marks})
    save_students(students)
    print(f"Student '{name}' added and saved to file.")


def delete_student():
    students = load_students()
    roll = input("Enter Roll Number to delete: ").strip()

    initial_length = len(students)
    students = [s for s in students if s["Roll Number"] != roll]

    if len(students) < initial_length:
        save_students(students)
        print(f"Student with Roll Number {roll} deleted successfully.")
    else:
        print("Student record not found.")


def search_student():
    students = load_students()
    roll = input("Enter Roll Number to search: ").strip()

    for s in students:
        if s["Roll Number"] == roll:
            print("\n--- Student Found ---")
            print(f"Roll Number : {s['Roll Number']}")
            print(f"Name        : {s['Name']}")
            print(f"Marks       : {s['Marks']}")
            return
    print("Student record not found.")


def display_all_students():
    students = load_students()
    if not students:
        print("\nNo student records found.")
        return

    print(f"\n{'Roll Number':<15}{'Name':<25}{'Marks':<10}")
    print("-" * 50)
    for s in students:
        print(f"{s['Roll Number']:<15}{s['Name']:<25}{s['Marks']:<10}")


def main():
    initialize_csv()
    while True:
        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student Record")
        print("2. Delete Student Record")
        print("3. Search Student by Roll No")
        print("4. Display All Records")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            delete_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_all_students()
        elif choice == "5":
            print("System shutting down. All data saved permanently.")
            break
        else:
            print("Invalid input. Please choose a number from 1 to 5.")


if __name__== "__main__":
    main()
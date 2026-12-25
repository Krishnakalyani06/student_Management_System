import json
import os

FILE = "students.json"

def load_students():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_students():
    with open(FILE, "w") as f:
        json.dump(students, f, indent=4)

students = load_students()

def add_student():
    name = input("Enter name: ")
    roll = input("Enter roll number: ")
    age = input("Enter age: ")

    students.append({"Name": name, "Roll": roll, "Age": age})
    save_students()
    print("Student added successfully!")

def view_students():
    for s in students:
        print(s)

def search_student():
    roll = input("Enter roll number: ")
    for s in students:
        if s["Roll"] == roll:
            print(s)
            return
    print("Student not found")

def delete_student():
    roll = input("Enter roll number: ")
    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            save_students()
            print("Deleted successfully!")
            return
    print("Student not found")

def update_student():
    roll = input("Enter roll number: ")
    for s in students:
        if s["Roll"] == roll:
            s["Name"] = input("Enter new name: ")
            s["Age"] = input("Enter new age: ")
            save_students()
            print("Updated successfully!")
            return
    print("Student not found")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        update_student()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")


import sqlite3

# Connect to database
conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")

conn.commit()


# CREATE - Insert student
def create_student():
    id = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter student course: ")

    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?)",
        (id, name, age, course)
    )

    conn.commit()
    print("Student added successfully!")


# READ - Display students
def read_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        for student in students:
            print(student)
    else:
        print("No students found.")


# UPDATE - Modify student
def update_student():
    id = int(input("Enter student ID to update: "))
    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    course = input("Enter new course: ")

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, course = ?
        WHERE id = ?
    """, (name, age, course, id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")


# DELETE - Remove student
def delete_student():
    id = int(input("Enter student ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?", (id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Create Student")
    print("2. Read Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_student()

    elif choice == "2":
        read_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

conn.close()

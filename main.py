
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    name TEXT,
    roll TEXT UNIQUE,
    branch TEXT
)
""")

conn.commit()

while True:
    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        branch = input("Enter branch: ")

        try:
            cursor.execute(
                "INSERT INTO students VALUES (?, ?, ?)",
                (name, roll, branch)
            )
            conn.commit()
            print("Student added successfully!")
        except sqlite3.IntegrityError:
            print("Roll number already exists!")

    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        if len(records) == 0:
            print("No student records found!")
        else:
            for student in records:
                print("Name:", student[0])
                print("Roll Number:", student[1])
                print("Branch:", student[2])
                print("----------------------")

    elif choice == "3":
        roll = input("Enter roll number to search: ")

        cursor.execute(
            "SELECT * FROM students WHERE roll = ?", (roll,)
        )
        student = cursor.fetchone()

        if student:
            print("Student Found!")
            print("Name:", student[0])
            print("Roll Number:", student[1])
            print("Branch:", student[2])
        else:
            print("Student not found!")

    elif choice == "4":
        roll = input("Enter roll number to update: ")

        cursor.execute(
            "SELECT * FROM students WHERE roll = ?", (roll,)
        )
        student = cursor.fetchone()

        if student:
            new_name = input("Enter new name: ")
            new_branch = input("Enter new branch: ")

            cursor.execute(
                "UPDATE students SET name = ?, branch = ? WHERE roll = ?",
                (new_name, new_branch, roll)
            )
            conn.commit()
            print("Student updated successfully!")
        else:
            print("Student not found!")

    elif choice == "5":
        roll = input("Enter roll number to delete: ")

        cursor.execute(
            "DELETE FROM students WHERE roll = ?", (roll,)
        )

        if cursor.rowcount > 0:
            conn.commit()
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")

conn.close()

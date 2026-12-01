import sqlite3

def add_student():
    name = input("enter student: ")
    try:
        age = int(input("enter student age:"))

        if age <=0:
            print("age must be greater than 0!")
            return

    except ValueError:
        print("please enter a valid number for age!")
        return
        
    course = input("enter student course:")

    connection = sqlite3.connect(r"D:\python learning\students.db")
    cursor = connection.cursor()

    cursor.execute("""INSERT INTO project_students(name,age,course)
    VALUES(?,?,?)""",(name,age,course))

    connection.commit()
    connection.close()

    print("student added succesfully")

def view_student():
    connection = sqlite3.connect(r"D:\python learning\students.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM project_students")
    students = cursor.fetchall()

    print("\n--- All students ---")

    if students:
        for student in students:
            print(student)

    else:
        print("no students found!")
    connection.close()
    
def search_student():
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Please enter a valid student ID!")
        return

    connection = sqlite3.connect(
        r"D:\python learning\students.db"
    )
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM project_students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student Found:", student)
    else:
        print("Student not found!")

    connection.close()

def update_student():
    try:
        student_id = int(input("Enter student ID: "))
        new_age = int(input("Enter new age: "))

        if new_age <= 0:
            print("Age must be greater than 0!")
            return

    except ValueError:
        print("Please enter valid numbers!")
        return

    connection = sqlite3.connect(
        r"D:\python learning\students.db"
    )
    cursor = connection.cursor()

    cursor.execute("""
    UPDATE project_students
    SET age = ?
    WHERE id = ?
    """, (new_age, student_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")

    connection.close()

def delete_student():
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Please enter a valid student ID!")
        return

    connection = sqlite3.connect(
        r"D:\python learning\students.db"
    )
    cursor = connection.cursor()

    cursor.execute("""
    SELECT * FROM project_students
    WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()

    if student is None:
        print("Student not found!")
        connection.close()
        return

    print("Student details:", student)

    confirm = input(
        "Are you sure you want to delete this student? (yes/no): "
    )

    if confirm.lower() == "yes":
        cursor.execute("""
        DELETE FROM project_students
        WHERE id = ?
        """, (student_id,))

        connection.commit()
        print("Student deleted successfully!")
    else:
        print("Deletion cancelled!")

    connection.close()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM ====")
    print("1. Add Student")
    print("2. View All Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("enter your choice:")

    if choice =="1":
        add_student()

    elif choice =="2":
        view_student()

    elif choice =="3":
        search_student()
    
    elif choice =="4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Exiting Student Management System...")
        break

    else:
        print("invalid choice! Try again. ")              
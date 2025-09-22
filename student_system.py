import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="anshika11!",
    database="StudentDB"
)
cursor = conn.cursor()
print("Connected to MySQL successfully!\n")

def menu():
    print("\n=== Student Record Management System ===")
    print("1. Add Student")
    print("2. Add Subject")
    print("3. Add Score")
    print("4. View All Students")
    print("5. View All Scores")
    print("6. Update Student")
    print("7. Delete Student")
    print("8. Analytics: Average Marks per Subject")
    print("9. Analytics: Average Marks per Student")
    print("10. Exit")
    choice = input("Enter your choice: ")
    return choice

def view_students():
    cursor.execute("SELECT * FROM Students")
    rows = cursor.fetchall()
    print("\n=== Students ===")
    for row in rows:
        print(row)

def view_subjects():
    cursor.execute("SELECT * FROM Subjects")
    rows = cursor.fetchall()
    print("\n=== Subjects ===")
    for row in rows:
        print(row)

def view_scores():
    cursor.execute("""
        SELECT S.Name, Sub.SubjectName, Sc.Marks, Sc.Grade
        FROM Scores Sc
        JOIN Students S ON Sc.StudentID = S.StudentID
        JOIN Subjects Sub ON Sc.SubjectID = Sub.SubjectID
    """)
    rows = cursor.fetchall()
    print("\n=== Scores ===")
    for row in rows:
        print(row)

def add_student():
    name = input("Enter Name: ")
    dob = input("Enter DOB (YYYY-MM-DD): ")
    gender = input("Enter Gender (Male/Female/Other): ")
    class_name = input("Enter Class: ")
    email = input("Enter Email: ")
    cursor.execute("SELECT * FROM Students WHERE Email=%s", (email,))
    if cursor.fetchone():
        print("Error: This email already exists!")
        return
    cursor.execute("INSERT INTO Students (Name, DOB, Gender, Class, Email) VALUES (%s, %s, %s, %s, %s)", (name, dob, gender, class_name, email))
    conn.commit()
    print("Student added successfully!")

def add_subject():
    name = input("Enter Subject Name: ")
    credits = input("Enter Credits: ")
    cursor.execute("SELECT * FROM Subjects WHERE SubjectName=%s", (name,))
    if cursor.fetchone():
        print("Error: This subject already exists!")
        return
    cursor.execute("INSERT INTO Subjects (SubjectName, Credits) VALUES (%s, %s)", (name, credits))
    conn.commit()
    print("Subject added successfully!")

def add_score():
    print("\nSelect Student:")
    view_students()
    student_id = input("Enter Student ID: ")
    print("\nSelect Subject:")
    view_subjects()
    subject_id = input("Enter Subject ID: ")
    marks = float(input("Enter Marks: "))
    grade = input("Enter Grade (A/B/C/D/F): ")
    cursor.execute("INSERT INTO Scores (StudentID, SubjectID, Marks, Grade) VALUES (%s, %s, %s, %s)", (student_id, subject_id, marks, grade))
    conn.commit()
    print("Score added successfully!")

def update_student():
    print("\nSelect Student to update:")
    view_students()
    student_id = input("Enter Student ID to update: ")
    name = input("Enter new Name: ")
    dob = input("Enter new DOB (YYYY-MM-DD): ")
    gender = input("Enter new Gender: ")
    class_name = input("Enter new Class: ")
    email = input("Enter new Email: ")
    cursor.execute("SELECT * FROM Students WHERE Email=%s AND StudentID != %s", (email, student_id))
    if cursor.fetchone():
        print("Error: This email already exists for another student!")
        return
    cursor.execute("UPDATE Students SET Name=%s, DOB=%s, Gender=%s, Class=%s, Email=%s WHERE StudentID=%s", (name, dob, gender, class_name, email, student_id))
    conn.commit()
    print("Student updated successfully!")

def delete_student():
    print("\nSelect Student to delete:")
    view_students()
    student_id = input("Enter Student ID to delete: ")
    cursor.execute("DELETE FROM Students WHERE StudentID=%s", (student_id,))
    conn.commit()
    print("Student deleted successfully!")

def avg_marks_subject():
    cursor.execute("SELECT Sub.SubjectName, AVG(Sc.Marks) AS AvgMarks FROM Scores Sc JOIN Subjects Sub ON Sc.SubjectID = Sub.SubjectID GROUP BY Sub.SubjectName")
    rows = cursor.fetchall()
    print("\n=== Average Marks per Subject ===")
    for row in rows:
        print(f"{row[0]}: {row[1]:.2f}")

def avg_marks_student():
    cursor.execute("SELECT S.Name, AVG(Sc.Marks) AS AvgMarks FROM Students S JOIN Scores Sc ON S.StudentID = Sc.StudentID GROUP BY S.Name ORDER BY AvgMarks DESC")
    rows = cursor.fetchall()
    print("\n=== Average Marks per Student ===")
    for row in rows:
        print(f"{row[0]}: {row[1]:.2f}")

while True:
    choice = menu()
    if choice == "1":
        add_student()
    elif choice == "2":
        add_subject()
    elif choice == "3":
        add_score()
    elif choice == "4":
        view_students()
    elif choice == "5":
        view_scores()
    elif choice == "6":
        update_student()
    elif choice == "7":
        delete_student()
    elif choice == "8":
        avg_marks_subject()
    elif choice == "9":
        avg_marks_student()
    elif choice == "10":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")

conn.close()

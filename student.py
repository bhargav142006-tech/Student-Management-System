from database import connect_db

def add_student(name, age, department, email):
    db = connect_db()
    cursor = db.cursor()

    query = """
    INSERT INTO students (name, age, department, email)
    VALUES (%s, %s, %s, %s)
    """

    values = (name, age, department, email)

    cursor.execute(query, values)
    db.commit()

    print("Student added successfully!")

    cursor.close()
    db.close()
def view_students():
    db = connect_db()
    cursor = db.cursor()

    query = "SELECT * FROM students"
    cursor.execute(query)

    records = cursor.fetchall()

    print("\n========== STUDENT RECORDS ==========")

    if not records:
        print("No student records found!")
    else:
        for student in records:
            print("--------------------------------")
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Department:", student[3])
            print("Email:", student[4])

    cursor.close()
    db.close()
def search_student(student_id):
    db = connect_db()
    cursor = db.cursor()

    query = "SELECT * FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if student:
        print("\n===== STUDENT FOUND =====")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Department:", student[3])
        print("Email:", student[4])
    else:
        print("Student not found!")

    cursor.close()
    db.close()
def update_student(student_id, name, age, department, email):
    db = connect_db()
    cursor = db.cursor()

    query = """
    UPDATE students
    SET name = %s, age = %s, department = %s, email = %s
    WHERE id = %s
    """

    values = (name, age, department, email, student_id)

    cursor.execute(query, values)
    db.commit()

    if cursor.rowcount > 0:
        print("Student details updated successfully!")
    else:
        print("Student not found or no changes made.")

    cursor.close()
    db.close()
def delete_student(student_id):
    db = connect_db()
    cursor = db.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))
    db.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

    cursor.close()
    db.close()

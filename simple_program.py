import sqlite3

DB_NAME = 'school.db'

def connect_db():
    return sqlite3.connect(DB_NAME)

def add_student(name,age,grade):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute('INSERT INTO students (name,age,grade) VALUES(?,?,?)', (name,age,grade))
    conn.commit()
    conn.close()

def read_student():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM students')
    data = cur.fetchall()
    conn.close()
    return data

## Extend this script to cover basis on update and deleting of records : 

def update_student(student_id, name = None, age = None, grade= None):
    conn = connect_db()
    cur = conn.cursor()
                         
    #Update method
    fields = []
    values = []

    if name is not None:
        fields.append("Name = ?")
        values.append(name)

    if age is not None:
        fields.append("Age = ?")
        values.append(age)

    if grade is not None:
        fields.append("Grade = ?")
        values.append(grade)

    if not fields:
        print("No fields to update.")
        conn.close()
        return


    query = f"UPDATE students SET {','.join(fields)} WHERE id = ?"
    values.append(student_id)
    cur.execute(query, values)
    conn.commit()
    conn.close()

    

#Delete method
def delete_student(student_id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute('DELETE FROM students WHERE id = ?',(student_id,))
    conn.commit()
    conn.close()

#Example usage
name = input("Enter Student Name : ")
age = int(input("Enter Student Age : "))
grade = input("Enter Student Grade : ")
##Add student
add_student(name,age,grade)
print(read_student())

##Update Student
print("Current Students: ")
print(read_student())
student_id = int(input("Enter the ID of the student you want to update: "))
new_name = input("Enter the new name (Or press enter to skip): ")
new_age = input("Enter the new age (Or press enter to skip): ")
new_grade = input("Enter the new grade (Or press enter to skip): ")
#Converts empty strings to None(i.e Dont Change This)
new_name = new_name if new_name.strip() != "" else None
new_age = int(new_age) if new_age.strip() != "" else None
new_grade = new_grade if new_grade.strip() != "" else None
#After updating
update_student(student_id, name=new_name , age=new_age,grade=new_grade)
print("\n After update: ")
print(read_student())


##Delete Student
student_id = int(input("Enter the ID of the student you want to delete: "))
delete_student(student_id)
print("After deleting: ")
print(read_student())
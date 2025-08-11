import mysql.connector
import csv

conn=mysql.connector.connect(
    host="localhost",
    username="root",
    password="root",
    database="db_5763"
)


c=conn.cursor()
def login():
    user = input("Enter username: ")
    pwd = input("Enter password: ")
    if user == "admin" and pwd == "admin123":
        print("Login successful!\n")
        return True
    else:
        print("Invalid credentials.")
        return False

def addStudent():
    id =int(input("Enter Student Id: "))
    name =(input("Enter Student Name: "))
    marks =int(input("Enter Student Marks: "))
    class1 =int(input("Enter Student Class: "))
    query="insert into student values(%s,%s,%s,%s)"
    val=(id,name,class1,marks)
    c.execute(query,val)
    conn.commit()
    print("Student record added Successfully...")
def getallstudent():
    query1="select * from student"
    c.execute(query1)
    x=c.fetchall()
    for row in x:
        print(f"{row[0]}  \t{row[1]}      \t{row[2]}       \t{row[3]} ")
def updatestudent():
    id = int(input("Enter which Student Id you want to update: "))
    name = input("Enter Student Name: ")
    marks = int(input("Enter Student Marks: "))
    class1 = int(input("Enter Student Class: "))
    val = (name, class1, marks, id)
    query3 = "UPDATE student SET name=%s, class=%s, marks=%s WHERE id=%s"
    c.execute("SELECT * FROM student WHERE id=%s", (id,))
    if  c.fetchone():
        c.execute(query3, val)
        conn.commit()
        print("Data updated successfully....")
    else:
        print("Student ID not found. No update performed.")
    
def deletestudent():
    query4="truncate  student" 
    c.execute(query4)
    conn.commit()
    print("Deleted Successfully") 
def stud_id():
    id=int(input("Enter which id data u want to see:"))
    query5="select * from student where id=%s"
    val=(id,)
    c.execute(query5,val)
    x=c.fetchone()
    if x:
        print(x)
    else:
        print("Id not Found")
def stud_name():
    name=(input("Enter which name data u want to see:"))
    query6="select * from student where name=%s"
    val1=(name,)
    c.execute(query6,val1)
    y=c.fetchone()
    if y:
        print("Student Data Found:", y)
    else:
        print("Name not found")
def asec_order():
    query7="select * from student order by marks asc"
    c.execute(query7)
    x=c.fetchall()
    for row in x:
        print(f"{row[0]}  \t{row[1]}      \t{row[2]}       \t{row[3]} ")
def sum_marks():
    query8="select sum(marks) from student"
    c.execute(query8)
    x=c.fetchall()
    print(x)
def avg_marks():
    query9="select avg(marks) from student"
    c.execute(query9)
    x=c.fetchone()
    print(x)
def export_to_csv():
    c.execute("SELECT * FROM student")
    rows = c.fetchall()
    with open('students.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Name', 'Class', 'Marks'])
        writer.writerows(rows)
    print("Student data exported to students.csv")


login()
ans='Y'
while(ans=='Y'):

    print("\t\t\t          STUDENT PORTAL")
    print("*"*100)
    print("\t\t\t 1. Add New Student")
    print("\t\t\t 2. Get All Student")
    print("\t\t\t 3. Update Student")
    print("\t\t\t 4. Delete Student")
    print("\t\t\t 5. Get Student By ID")
    print("\t\t\t 6. Get Student By Name")
    print("\t\t\t 7. Get All Student Data in Ascending Order")
    print("\t\t\t 8. Get All Student total Marks ")
    print("\t\t\t 9. Get Average Student Marks ")
    print("\t\t\t 10. Generate CSV file ")
    print("-"*100)
    choice=int(input("Enter your choice: "))
    if choice==1:
        addStudent()
    elif choice==2:
        getallstudent()
    elif choice==3:
        updatestudent()
    elif choice==4:
        deletestudent()
    elif choice==5:
        stud_id()
    elif choice==6:
        stud_name()
    elif choice==7:
        asec_order()
    elif choice==8:
        sum_marks()
    elif choice==9:
        avg_marks()
    elif choice==10:
        export_to_csv()
    ans=input("Do u want to continue?....Please specify your answer ")
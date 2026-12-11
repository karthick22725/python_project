import sqlite3
connection = sqlite3.connect("studentinfo.db")

connection.execute("create table if not exists studentinfo(id integer primary key, name varchar, age number, dept varchar, email varchar, phone varchar)")


def add_student():
    name= input("ENTER THE NAME:").strip()
    age= input("ENTER THE AGE:").strip()
    dept=input("ENTER THE DEPARTMENT:").strip()
    email=input("ENTER THE EMAIL:").strip()
    phone=input("ENTER THE PHONE NUMBER:").strip()
    if not name or not dept: 
        print("NAME AND DEPT CANT BE EMPTY")
    elif not age.isdigit() or not(15<= int(age) <=30):
        print("AGE SHOULD BE IN NUMBER AND BETWEEN 15 TO 30")
    elif not phone.isdigit() or len(phone) != 10:
        print("PHONE NUMBER MUST BE 10 DIGIT")
    elif '@' not in email or '.' not in email:
        print("EMAIL FORMAT ISNT CORRECT")
    else:
        connection.execute("insert into studentinfo (name,age,dept,email,phone) values(?,?,?,?,?)",(name,age,dept,email,phone))
        print("STUDENT INFORMATION INSERTED SUCCESSFULLY...")
        connection.commit()

            
def view_student():
    a = connection.execute("select * from studentinfo")
    row = a.fetchall()
    if not row:
        print("NO INFOMATION.. NULL")
        return
    else:
        for i in row:
            print("{:>5} {:>15} {:5} {:>7} {:>20} {:>14}".format(i[0],i[1],i[2],i[3],i[4],i[5]))

def delete_student():
    del_student=input("ENTER THE STUDENT NAME TO DELETE:").strip()
    a = connection.execute("select * from studentinfo where name = ?",(del_student, ))
    row = a.fetchall()
    if row:
        if len(row) >=2:
            while True:
                for student in row:
                    print(
                        "ID:", student[0],
                        "| NAME:",student[1],
                        "| AGE:",student[2],
                        "| DEPARTMENT:",student[3],
                        "| EMAIL:",student[4],
                        "| PHONE:",student[5]    
                    )
                id=input("ENTER THE ID TO DELETE:")
                check = connection.execute("select * from studentinfo where id= ? and name = ?",(id,del_student))
                reject = 'yes'
                if check.fetchone():
                    break
                else:
                    print("WRONG ID")
        else:
            id =row[0][0]
            print(row)
            reject = input("DO YOU WANT TO DELETE...? (YES/NO)").strip().lower()
        if reject =='yes':    
            delete = connection.execute("delete from studentinfo where id= ?",(id,))
            connection.commit()
            print("DELETED SUCCESSFULLY...")
        else:
            print("DELECTION UNSUCESSFUL..")
            
    else:
        print("NOT EXIST...")
        return

                


def search_student():
        search_name = input("ENTER THE STUDENT NAME TO SEARCH:").strip()
        if not search_name:
            print("SEARCH NAME SHOULD NOT EMPTY...")
            return    
        
        a = connection.execute("select * from studentinfo where name like ?",(f"%{search_name}%",))
        row = a.fetchall()

        if not row:
            print("SEARCH NAME NOT EXIST..")
            return
        else:
            for i in row:
                print("{:>5} {:>15} {:5} {:>7} {:>20} {:>14}".format(i[0],i[1],i[2],i[3],i[4],i[5]))

def update_student():
    update_name=input("ENTER THE NAME TO UPDATE INFOMATION:")
    a = connection.execute("select * from studentinfo where name = ?",(update_name ,))
    row = a.fetchall()
    if row:
        if len(row) == 1:
            student_id= row[0][0]
        else:
            while True:
                for student in row:
                        print(
                            "ID:", student[0],
                            "| NAME:",student[1],
                            "| AGE:",student[2],
                            "| DEPARTMENT:",student[3],
                            "| EMAIL:",student[4],
                            "| PHONE:",student[5]    
                        )
                student_id = input("ENTER THE ID TO UPDATE:")
                check = connection.execute("select * from studentinfo where name =? and id =?",(update_name, student_id))
                if check.fetchone():
                    break
                print("WRONG ID...")

        while True:
            current_row = connection.execute("select * from studentinfo where id = ?", (student_id,)).fetchone()
            print(f"ID: {current_row[0]} | Name: {current_row[1]} | Age: {current_row[2]} | Dept: {current_row[3]} | Email: {current_row[4]} | Phone: {current_row[5]}")
            print("(1) CHANGE THE NAME")
            print("(2) CHANGE THE AGE")
            print("(3) CHANGE THE DEPARTMENT")
            print("(4) CHANGE THE EMAIL")
            print("(5) CHANGE THE PHONE NUMBER")
            print("(6) EXIT ")
            try:
                choice= int(input("ENTER THE CHOICE:"))
            except ValueError:
                print("ENTER THE NUMBER BETWEEN 1 TO 6..")
                continue
            match choice:
                case 1:
                    update_name = input("UPDATE NAME:")
                    if not update_name:
                        print("ENTER NAME TO UPDATE.. ")
                    else:
                        connection.execute("update studentinfo set name =? where id =?",(update_name, student_id))
                        connection.commit()
                case 2:
                    update_age = input("UPDATE AGE:")
                    if not update_age or not update_age.isdigit() or not 15 <= int(update_age) <= 30:
                        print("ENTER CORRECT AGE AND AGE SHOULD BE BETWEEN 15 TO 30")
                    else:
                        connection.execute("update studentinfo set age=? where id=?",(update_age, student_id))
                        connection.commit()
                case 3:
                    update_dept = input("UPDATE DEPARTMENT:")
                    if not update_dept:
                        print("ENTER DEPARTMENT TO UPDATE..")
                    else:
                        connection.execute("update studentinfo set dept=? where id=?",(update_dept, student_id))
                        connection.commit()
                case 4:
                    update_email = input("UPDATE EMAIL:")
                    if not update_email or '@' not in update_email or '.' not in update_email:
                        print("ENTER VAILD EMAIL...")
                    else:
                        connection.execute("update studentinfo set email=? where id=?",(update_email, student_id))
                        connection.commit()
                case 5:
                    update_phone = input("UPDATE PHONE NUMBER:")
                    if not update_phone or  not update_phone.isdigit() or len(update_phone) !=10:
                        print("ENTER VALID PHONE NUMBER...")
                    else:
                        connection.execute("update studentinfo set phone=? where id=?",(update_phone, student_id))
                        connection.commit()
                case 6:
                    break
                case _:
                    print("INVALID CHOICE..")
    else:
        print("UPDATE NAME NOT EXIST..")
        return


while True:
    print("=" * 30)
    print("STUDENT MANAGEMENT")
    print("=" * 30)
    print("(1) ADD STUDENT")
    print("(2) VIEW STUDENT")
    print("(3) DELETE STUDENT")
    print("(4) SEARCH STUDENT")
    print("(5) UPDATE STUDENT")
    print("(6) EXIT..")
    try:
        choice =int(input("ENTER THE CHOICE "))
    except ValueError:
        print("ENTER THE CHOICE BTW 1 TO 6")
        continue
    match choice:
        case 1:
            add_student()
        case 2:
            view_student()
        case 3:
            delete_student()
        case 4:
            search_student()
        case 5:
            update_student()
        case 6:
            break
        case _:
            print("invalid choice")

connection.commit()
connection.close()

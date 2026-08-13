FILE = "student.txt"

def save_stu():
    sname = input("Enter the student name :")
    sid = input("Enter the student ID :")
    scourse = input("Enter the student course :")
    sage = input("Enter the student age :")

    with open(FILE, 'a') as f:
        f.write(f"Student Name : {sname} | Student ID : {sid} | Student Course : {scourse} | Student Age : {sage}\n\n")


def search_stu():
    sname = input("Enter the student name :")

    with open(FILE, 'r') as f:
        for line in f:
            if sname in line:
                print(line)
                print("Student found successfully!")
  
def update_stu():
    sname = input("Enter the student name :")
    sid = input("Enter the student ID :")
    scourse = input("Enter the student course :")
    sage = input("Enter the student age :")

    data=[]

    with open(FILE, 'r') as f:
        for line in f:
            if sname in line:
                data.append(f"Student Name : {sname} | Student ID : {sid} | Student Course : {scourse} | Student Age : {sage}\n\n")  
            else:
                data.append(line)    

    with open(FILE, 'w') as f:
        for line in data:
            f.write(line)  


def view_stu():
    with open(FILE, 'r') as f:
        for line in f:
            print(line)

def delete_stu():
    sname = input("Enter the student name :")

    data=[]

    with open(FILE, 'r') as f:
        for line in f:
            if sname not in line:
                data.append(line)

    with open(FILE, 'w') as f:
        for line in data:
            f.write(line)            

while True:
    print("1. Save student :")
    print("2. Search student :")
    print("3. Update student :")
    print("4. View student :")
    print("5. Delete student :")
    print("6. Exit")

    choice = input("Enter your choice :")

    match choice:
        case "1":
            save_stu()
        case "2":
            search_stu()
        case "3":
            update_stu()
        case "4":
            view_stu()
        case "5":
            delete_stu()
        case "6":
            print("Exiting.....")
            break
        case _:
            print("Invalid Choice..")                    
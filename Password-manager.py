pass_manager = "kunal.txt"

def save_pass():
    website = input("enter the website name :")
    password = input("enter the password :")

    with open(pass_manager, 'a') as f:
        f.write(f'{website} : {password}\n')
        print("password saved successfuly!")
        

def get_pass(): 
    website = input("enter the wensite :")

    with open(pass_manager, 'r') as f:
        for line in f:
            if website in line:
                print(line)

def update_pass():
    website = input("enter the wensite :")
    new_password = input("enter the new password :")

    data=[]

    with open(pass_manager, 'r') as f:
        for line in f:
            if website in line:
                data.append(f'{website} : {new_password}\n')
            else:
                data.append(line)    

    with open(pass_manager, 'w') as f:
        for line in data:
            f.write(line)            



def delete_pass():
    website = input("enter the website :")

    data=[]

    with open(pass_manager, 'r') as f:
        for line in f:
            if website not in line:
                data.append(line)

    with open(pass_manager,'w') as f:
        for line in data:
            f.write(line)            

while True:
    print("1. SAVE PASSWORD!")
    print("2. GET PASSWORD!")
    print("3. UPDATE PASSWORD!")
    print("4. DELETE PASSWORD!")
    print("5. EXIT!")

    choice = input("enter the choice :")

    if choice == "1":
        save_pass()
    elif choice == "2":
        get_pass()
    elif choice == "3":
        update_pass()
    elif choice == "4":
        delete_pass()
    elif choice == "5":
        break
    else:
        print("Invalid choice")
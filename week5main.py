import WEEKFIVEPROJECTMAIN 

def main():
 while True:
    print("---\nWELCOME TO UNIVERSITY OF STUDENT RECORDS---\n")
    print("1. add student")
    print("2. view student")
    print("3. update student")
    print("4. delete student")
    choice = int(input("enter your choice: "))
    
    if choice == 1:
        WEEKFIVEPROJECTMAIN.add_student()
    elif choice == 2:
       WEEKFIVEPROJECTMAIN. view_student()
    elif choice == 3:
        WEEKFIVEPROJECTMAIN.update_student()
    elif choice == 4:
        WEEKFIVEPROJECTMAIN.delete_student()
    else:
        print("invalid input")
if __name__ == "__main__":
    main()
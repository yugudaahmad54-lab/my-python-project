Phone_book = {}

while True:
    print("/welcome to your phone book app")
    print("1 add contact")
    print("2 search contact")
    print("3 update contact")
    print("4 delete conatact")
    print("5 view all contact")
    print("6 exit")
    
    choice = int(input("enter your choice 1-6"))
    
    if choice == 1:
        name = input("Enter name")
        number = input("enter number")
        Phone_book[name] = number
        print(name, "Added successfully")
        
    elif choice == 2:
        search = input("search a name")
        if name in Phone_book:
            print(f"{name} : {Phone_book[name]}")
        else:
            print("name not found")
    elif choice == 3:
        update = input("search name to update")
        if update in Phone_book:
            new_name = input("enter new name")
            new_number = input ("enter new number")
            Phone_book = new_name
            Phone_book[{name}] = new_number
        else:
            print("name not found")
    elif choice == 4:
        dele = input("enter name to delete")
        if dele in Phone_book:
            Phone_book.pop(dele)
            print("deleted successfully")
        else:
            print("name not found")
    elif choice == 5:
        if Phone_book:
            print("all contact")
            for name, number in Phone_book.items():
                print(f"name {name} -> {number}")
        else:
                print("phone book is empty")
    elif choice == 6:
        print("exiting bye...")
        break
    else:
        print("invalid choice")
        
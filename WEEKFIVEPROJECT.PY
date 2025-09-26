import json
import os
from pathlib import Path
import logging
def add_student():
    logging
    Name =  input("enter your name ")
    age = int (input("enter your age "))
    id =  input("enter your id ")
    grade = input("enter your grade ")
    
    
    try:
        if not Name.isalpha():
            raise ValueError("Name must not contain numbers")
        if not grade.isalpha() and len(grade) > 1:
            raise ValueError("Grade must be a single character only")
        
        student = {"name" : Name, "age" : age, "id" : id, "grade" : grade}
        
        if not os.path.exists("student.json"):
            with open("student.json", "w") as f:
                json.dump([], f)
        
        with open("student.json", "r") as f:
            students = json.load(f)
            
        students.append(student)
        
        with open("student.json", "w") as f:
            json.dump(students, f, indent=4)
            
            print("student added successfully")
            
    except ValueError as e:
        print(f"Error {e}")

def view_student():
    with open("student.json", "r") as f:
        student = json.load(f)
        for i in student:
            print(i)

def update_student():
    
   update = input("enter studentt id to update: ")
   
   with open("student.json", "r") as f:
       students = json.load(f)
       
   found = False   
   for student in students:
        if update ==  student["id"]:
            
            new_name = input("enter new name")
            new_age = input("enter new age")
            new_id = input("enter new id")
            new_grade = input("enter new grade")
            
            
            student["name"] = new_name
            student["age"] = new_age
            student["id"] = new_id
            student["grade"] = new_grade
            
            found = True
            break
        
        if found:    
         with open("student.json", "w") as f:
           json.dump(students, f, indent=4)
           print("student updated successfully")
        else:
            print("student not found")
        
        
    
    
def main():
    
    print("\n---WELCOME TO STUDENT MANAGEMENT DATABASE---\n")
    print("1. add student")
    print("2. view student")
    print("3. update student details")
    choice = int(input("enter your choice: "))

    
    if choice == 1:
        add_student()
    elif choice == 2:
        view_student()
    elif choice == 3:
        update_student()
    else:
        print("invalid input")
if __name__ == "__main__":
    main()
import json
import os
from pathlib import Path
import logging

logging.basicConfig(
        filename="week5_logging.txt", 
        level=logging.INFO,
        format="%(asctime)s- %(levelname)s- %(message)s"
        )
    
def add_student():

    name = input("enter student name: ")
    id = input("enter student id: ")
    age = int(input("enter student age: "))
    grade = input("enter student grade: ")
    
    try:
        if not name.isalpha():
            raise ValueError("Name must be letters only")
        if not grade.isalpha() and len(grade) > 1:
            raise ValueError("Grade must be a single character only")
        
        student = {"name" : name, "id" : id, "age" : age, "grade" : grade}
        
        if not os.path.exists("week5_student_project.json"):
            with open("week5_student_project.json", "w") as f:
                json.dump([], f)
                
        with open("week5_student_project.json", "r") as f:
               students = json.load(f)
                    
        students.append(student)
                    
        with open("week5_student_project.json", "w") as f:
            json.dump(students, f, indent=4)
            logging.info("student added successfully")
                
    except ValueError as e:
        print(f"Error {e}")
        logging.info(f"Error occured {e}")


def view_student():
    with open("week5_student_project.json", "r")as f:
        students = json.load(f)
        for student in students:
            print(student)


def update_student():
    update = input("enter student id to update: ")
  
    with open("week5_student_project.json", "r")as f:
        students = json.load(f)
    try:
        if not os.path.exists("week5_student_ptoject.json"):
            raise ValueError("file not found")
    except ValueError as e:
        
     found = False
        
    for student in students:
        if student["id"] == update:
            new_name = input("enter student new name: ")
            new_id = input("enter student new id: ")
            new_age = input("enter student new age: ")
            new_grade = input("enter student new grade: ")
                
            student["name"] = new_name
            student["id"] = new_id
            student["age"] = new_age
            student["grade"] = new_grade
            
            found = True
            
        if found:
            with open("week5_student_project.json", "w")as f:
                json.dump(students, f, indent=4)
                print("update successfully")
                logging.info("Updated successfully")
        else:
            print("student not found")
            logging.info("Student not found")


def delete_student():
    update = input("enter student id to delete: ")
    
    with open("week5_student_project.json", "r")as f:
        students = json.load(f)
        
    new_students = [student for student in students if student["id"] != update]
    
    if len(new_students) == len(students):
        print("Np student found")
    else:
        print("student deleted")
    
    
    with open("week5_student_project.json", "w")as f:
        json.dump(new_students, f, indent=4)
        logging.info("Student deleted successfully")


"""
import student_utils

def main():
    print(student_utils.greet("ahmad"))
    
score = 45
print(f"mark {score} is pass? {student_utils.is_pass(score)}")

grade = student_utils.get_grade(65)
print(f"Grade for 65 = {grade}")

if __name__ == "__main__":
    main()


import  maths_utils

def main():

 maths_utils.square()
 
if __name__ == "__main__":
    main()

import greetings_utils

def main():
    greetings_utils.hello(name="hilwaty")
    
if __name__ == "__main__":
    main()


import bank_uitls

while True:
 def main():
    print("\n---WELCOME---\n")
    print("what would you like to do")
    print("1. deposit")
    print("2. withdraw")
    choice = int(input("enter your choice"))
    
    if choice == 1:
        bank_uitls.deposit()
    elif choice == 2:
        bank_uitls.withdraw()
    else:
        print("Invalid input")
 if __name__ == "__main__":
    main()
"""  

from pathlib import Path

n = Path.cwd

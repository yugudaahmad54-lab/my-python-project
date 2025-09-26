"""
city = "Abuja"
Country = "NIGERIA"
population = 10000000

print(city, Country, population)

favoriteFood = "OKRO"
birthYear = 2002
height = 5.11
likePython = True

print(type(favoriteFood))
print(type(birthYear))
print(type(height))
print(type(likePython))

FirstName = "Ahmad"
LastName = "yuguda"

print("My Full Name is",FirstName, LastName)


a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

name = "ahmad"
age = 22
print(f"my name is {name} and i am {age} years old")


user_name = input("Enter your name ")
print("hello",user_name)

x = 20
y = 6

print("the sum is",x + y)
print("the subtraction is",x - y)
print("the multiplicatio is",x * y)
print("the division is",x / y)
print("the floor division is",x // y)
print("the reminder is",x %y)
print("the exponent is",x ** y)

name = input("enter your name ")
age = input("enter your age ")

print(f"your name is {name} and you are {age} years old")

a = 2
b = 5
c = 3

print("The exponent is",a ** b)
print("The exponent is",b ** c)


name = input("Enter your name ")
Name = input("Enter your last name")
age = int(input("Enter your year of birth "))
FavSubject = input("Whats your coding skills level")
currentAge = 2025- age
WillB = currentAge + 10


print("Hello {name} {Name} you are {currentAge} years olds, your coding skills so far {FavSubject}, in ten years you will be {WillB}")
 

age = int(input("Enter your age to check if you're , minor,adult or senior citizen "))

if age < 18:
   print("You are a minor!")
elif age > 18 < 59:
   print("You are an adult!")
else:
    print("You are a senior citizen!")

rows = 9

for i in range(rows, 0, -1):
    for j in range(i):
        print("*", end="")
    print()

secret_number = 10
attempt = 0

while attempt < 3:
    N = int(input("Guess a number from 1-10"))
    attempt += 1
    
    if N == secret_number:
        print("you won")
        break
else:
    print("try again")
    
    if attempt == 3:
        print("game over")

secret_number = 8
attempts = 0

while attempts < 4:
    N = int(input("guess a number from 1-10"))
    attempts += 1
    
    if N == secret_number:
        print("you won")
        break
    elif N < secret_number:
        print("HINT: TO low")
    elif N > secret_number:
        print("HINT: To high")

    if attempts == 4:
            print("GAME OVER!!")
    else:
        print("Invalid input")

def challenge(name, country, city):
    sentence = f"My name is {name} i am from {country} i reside in {city}"
    return sentence 
result = challenge("ahmad", "nigeria", "karu")

print(result)
print(result.upper())
    
def my_function(Name="guest"):
    return f"hello {Name}"

print(my_function("ahmad"))
print(my_function())

    
def profile(name="Guest", age = 0, country = "Unkown"):
    return f"my name is {name}, i am {age} years old i am from {country}"

print(profile("ahmad", 23, "Nigeria"))
print(profile("ahmad", 23))
print(profile("ahmad", "Nigeria"))
print(profile())
    
    
def math_opp(a, b):
    return f"{a + b}, {a * b}, {a / b}"
sum_result, product_result, difference_result = math_opp(10,3)
print(f"sum:")

friends = ['Aisha', 'Rukkus', 'Fatima', 'Guarantee', 'Amisco']

print(friends[0])
print(friends[-1])
print(friends[2])

print("-------")


names = ["ahmad", "hilwaty", "modi", "amisco"]

names.append("momma")
print(names)

names.extend(["yuguda", "fadila"])
print(names)

fruits = ["apple", "banana"]

fruits.append("grape")
print(fruits)

fruits.insert(0, "watermelon")
print(fruits)

fruits.pop()
print(fruits)

fruits.remove("banana")
print(fruits)
 
fruits = ["cherry", "grape", "banana"]
foods = ["amala", "tuwo", "rice"]

cars = ("bmw", "honda", "merc")

fruits.append("mango")

print(fruits)

print(fruits[0:2])

for i in fruits:
    print(i, end=" ")


student = {
    "name" : "ahmad",
    "age"  : 22,
    "course" : "python"
}

student["grade"] = "A"
student["age"] = 23


print(student.keys())
print(student.values())

cart = {
   "1" : {"name" : "ahmad", "age" : 23, "grade" : "B"},
    "2" : {"name" : "fatima", "age" : 22, "grade" : "C"},
    "3" : {"name" : "modi", "age" : 23, "grade" : "A"}
}
print(cart["2"] ["name"])

cart["1"]["grade"] = "A"

cart["1"]["course"] = "backend"
cart["2"]["course"] = "backend"
cart["3"]["course"] = "backend"

for sid, info in cart.items():
    print(sid, ":", info)


days = ("monday", "tuesday", "wednessdsay", "thursday", "friday", "saturday", "sunday")

print(days[0])
print(days[6])

numbers = ( 1, 2, 1, 2, 3, 6, 7, 3, 5)


Phone_book = {
    "hilwaty" : "07063500839",
    "me" : "09068681230",
    "obaje" : "09022553615",
    "modi" : "07077313213",
    "delete" : "1111111111"
    

""" 

"""
FUNCTIONS
"""
"""
def simple_calculator(a,b):
    sum = a + b
    sub = a - b
    div = a / b
    mul = a * b
    return sum, sub, div, mul
print(simple_calculator(12, 3))
"""

"""
def greet(name="guest", age="invalid"):
    print(f"hello, {name} you are {age} years old")
    
greet()
greet("Hilwaty", 21)
""" 
"""
def ATM(balance, withdraw):
    if withdraw <= balance:
        bal = balance - withdraw
        print("new balance is", bal)
    else:
        print("insufficient funds")
        
ATM(10000, 3000)
ATM(5000, 900)
ATM(2000, 2300)
""" 
"""
default argument
def travel(name, age=20):
    print(f"{name} is {age} years old")

travel("ahmad")
travel("yuguda", 58)
""" 

"""
keyword argument
def travel(name, destination="abuja", days=20):
    print(f"{name} is traveling to {destination} and is spending {days} days")

travel("ahmad")
travel(name="modi", destination="yola")
travel(days=21, destination="gulak", name="yuguda")
"""
"""
name = "ahmad"

def show_number():
    name = "hilwaty" 
    print("inside", name)

show_number()
print("global", name)
 
count = 0

def increment():
    global count
    count += 1
increment()
increment()
increment()
increment()
increment()
print(count)
"""

"""WEEK 5"""
"""
import random


M = random.randint(1, 20)
N = int(input("Guess a number from 1-20 :"))

while M != N:
    if N < M:
        print("HINT GUESS LOW")
    else:
        print("HINT GUESS HIGH")
    N = int(input("Guess a number from 1-20 :"))
    
print("you won secret number is", M)
"""
"""
with open("food.txt", "w") as f:
    f.write("yam\n")
    
with open("food.txt", "a") as f:
    f.write("rice\n")
    f.write("potato\n")
    f.write("spaghetti\n")
    
with open("food.txt", "r") as f:
    lines = f.readlines()
    print(f"total food, {len(lines)}")
def age_checket():
    try:
        num = int(input("Enter number"))
        
        if num < 1 or num > 10:
            raise ValueError("number must be between 1-10")
        
        print(f"valid number")
    except ValueError as e:
        print(f"Error{e}")
age_checket()
""" 
"""
def date():
    from datetime import datetime
    
    d = datetime.today()
    
    print(d)
    
date()


class fruit:
    
 name = ""
 color = ""
 
fruit1 = fruit()
fruit2 = fruit()
fruit3 = fruit()

fruit1.name = "apple"
fruit1.color = "red"

fruit2.name = "banana"
fruit2.color = "green"

fruit3.name = "Orange"
fruit3.color = "orange"

fruit()

print(f"fruit name is {fruit1.name} color is {fruit1.color}")
print(f"fruit name is {fruit2.name} color is {fruit2.color}")
print(f"fruit name is {fruit3.name} color is {fruit3.color}")


class Books:
    title = ""
    author = ""
    year = ""
    
book1 = Books()
book2 = Books()

book1.title = "1984"
book1.author = "Orwell"
book1.year = "1949",

book2.title = "Rich Dad Poor Dad"
book2.author = "Robert Kiyoski"
book2.year = "1997"

print(f"You searched {book2.title} author is {book2.author} year of release is {book2.year}")
print(f"You searched {book1.title} author is {book1.author} year of release is {book1.year}")


class Phone():
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def calling(self, number):
        print(f"calling {number} from {self.brand} {self.model}")
        
phone1 = Phone("Iphone", "12PRO")
phone2 = Phone("Samsung", "S21")

phone1.calling(number="09068681200")
phone2.calling(number="07032197962")


class Bank():
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"deposited {amount} new account balance {self.balance}")
            
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        elif amount < self.balance:
            self.balance -= amount
            print(f"successful new balance {self.balance}")
            
    def get_balance(self):
        print(f"Account balance is {self.balance}")

acc1 = Bank("ahamd", 100)
acc2 = Bank("modi", 100)


acc1.deposit(10)
acc1.withdraw(20)
acc1.get_balance()

acc2.deposit(20)
acc2.withdraw(27)
acc2.get_balance()



class Student():
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
        
    def introduce(self):
        print(f"Hi my name is {self.name} i am {self.age} i'm in {self.grade}")
        
stu1 = Student("ahmad", 22, "LV2")
stu2 = Student("modi", 20, "LV3")

stu1.introduce()
stu2.introduce()

class Bank():
    def __init__(self, balance, owner):
        self.balance = balance
        self.owner = owner
        
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Successfull Amount Deposited {amount} and balance is {self.balance}")
        else:
            print("Invalid transaction")
            
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Successful new Balance {self.balance}")
        else:
            print("Insufficient funds")
            
    def check(self):
        print(f"Balance {self.balance}")
        
    def transfer(self, amount, other_account):
        if self.balance >= amount:
            self.balance -= amount
            other_account.balance += amount
            print(f"Transferred {amount} from {self.owner} to {other_account}")
        else:
            print(f"Transferred failed {self.owner} insufficient funds")
            
acc1 = Bank(0, "Ahmad")
acc2 = Bank(0, "Modi")

acc1.deposit(100)
acc1.withdraw(90)
acc1.check()

acc2.deposit(1000)
acc2.withdraw(1200)
acc2.check()
acc2.transfer(200, acc1)

class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        
    def show_info(self):
        print(f"Student: {self.name} Age: {self.age} ID: {self.student_id}")
        
class Teacher(Person):
    def __init__(self, name, age, teacher_id):
        super().__init__(name, age)
        self.teacher_id = teacher_id
    
    def show_info(self):
        print(f"Teacher: {self.name} Age: {self.age} ID: {self.teacher_id}")
        
student = Student("ahmada", 22, "123")
teacher = Teacher("Code buddy", 24, "456")

student.show_info()
teacher.show_info()

class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

class Car(Vehicle):
    def __init__(self, brand, year, doors):
        super().__init__(brand, year)
        self.doors = doors
        
    def show_info(self):
        print(f"Brand: {self.brand} Year: {self.year} has {self.doors} doors")
        
class Bike(Vehicle):
    def __init__(self, brand, year, road):
        super().__init__(brand, year)
        self.road = road
        
    def show_info(self):
        print(f"Brand: {self.brand} Year: {self.year} is on the {self.road}")
        
car = Car("BMW", 2005, "4")
bike = Bike("Honda", 2020, "Abuja road")

car.show_info()
bike.show_info()

class AuthMethod:
    def authenticate(self, user):
        pass
        
class passwordAuth(AuthMethod):
    def authenticate(self, user):                                             
        print(f"Authenticating {user} with password........... successful")
        
class OTPAuthen(AuthMethod):
    def authenticate(self, user):
        print(f"Authenticating {user} with one time OTP......... successful")
    
class FingerPrintAuth(AuthMethod):
    def authenticate(self, user):
        print(f"Authenticating {user} with fingerprint........ successful")
        
auth_methods = [passwordAuth(), OTPAuthen(), FingerPrintAuth()]

for method in auth_methods:
    method.authenticate("ahmad")

class PaymentProcessor:
    def process_payment(self, amount):
        pass
    
class PayPalProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Processing {amount} payment via PayPal.........Successful")
        
class StripeProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"processing {amount} payment via Stripe..............Successful")
        
class BankTransferProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Processing {amount} payment via Bank Transfer............Successful")

payments = [PayPalProcessor(), StripeProcessor(), BankTransferProcessor()]

for pay in payments:
    pay.process_payment(1000)

class DataBase:
    def connect_database(self):
        pass
    
    def query(self, sql):
        pass

class MySQLDatabase(DataBase):
    def connect_database(self):
        print("\nConnect to MySQL database")
        
    def query(self, sql):
       print(f"\nExecuting MySQL on MySQL: {sql}")
       
class PostgreSQLDataBase(DataBase):
    def connect_database(self):
        print("\nConnected to PostgreSQLDatabase")
        
    def query(self, sql):
        print(f"\nExecuting PostgreSQLDatabase on PostgreSQLDatabase: {sql}")
        
class MongoDBDatabase(DataBase):
    def connect_database(self):
        print("\nConnected to MongoDBDatabase")
        
    def query(self, sql):
        print(f"\nExecuting task on MongoDBDatabase: {sql}")
        
class SQLiteDatabase(DataBase):
    def connect_database(self):
        print("\nConnected to SQLiteDatabase")
        
    def query(self, sql):
        print(f"\nExecuting Task on SQLiteDatabase: {sql}")
        
        
SQL = [MySQLDatabase(), PostgreSQLDataBase(), MongoDBDatabase(), SQLiteDatabase()]

for i in SQL:
    i.connect_database()
    i.query("SELECT * FROM user")
 

class ProcessGateway:
    def connect(self):
        pass
    
    def process_payment(self, amount):
        pass
        
class PayPalGateway(ProcessGateway):
    def connect(self):
        print("\nConnect to Paypal Gateway")
        
    def process_payment(self, amount):
        print(f"Process payment through PayPalGateway amount {amount}")
        
class StripeGateway(ProcessGateway):
    def connect(self):
        print("\nConnect to Stripe Gateway")
        
    def process_payment(self, amount):
        print(f"Process payment through StripeGateway amount {amount}")

class CryptoGateway(ProcessGateway):
    def connect(self):
        print("\nConnect to cryptoGateway")
        
    def process_payment(self, amount):
        print(f"Process payment through cryptoGateway amount {amount}")
        

class BankTransferGateway(ProcessGateway):
    def connect(self):
        print("\nConnect to BankTransferGateway")
        
    def process_payment(self, amount):
        print(f"Process payment through BankTransferGateway amount {amount}")
        
gateways = [
    PayPalGateway(),
    StripeGateway(),
    CryptoGateway(),
    BankTransferGateway()
]
for gateway in gateways:
    gateway.connect()
    gateway.process_payment(1000)

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
class Deposit(BankAccount):
    def __init__(self, owner, balance, amount):
        super().__init__(owner, balance)
        self.amount = amount
        if amount > 0:
            self.__balance += amount
            print(f"Successful amount deposited: {self.amount}")
            
class WithDraw(BankAccount):
    def __init__(self, owner, balance, amount):
        super().__init__(owner, balance)
        self.amount = amount
        if amount <= self.__balance:
            print(f"Successful balance: {self.__balance}")
        else:
            print("Insufficient funds")
            
class GetBalance(BankAccount):
    def __init__(self, owner, balance):
        super().__init__(owner, balance)
        return self.__balance

acc = ("ahmad", 1000)



class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Successful Amount {amount} deposited")
            
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Approved {amount} ")
            return True
        else:
            print(f"Insufficient funds {amount} withdrawal denied")
            return False
    
    def get_balance(self):
        return self.__balance
    
    
class Savings_account(Account):
    def __init__(self, owner, __balance=0):
        super().__init__(owner, __balance)
        
    def withdraw(self, amount):
        if amount > 50000:
            print(f "Withdrawal of {amount} denied max withdawal at a time (50000)")
            return False
        return super().withdraw(amount)
    
class CurrentAccount(Account):
    def __init__(self, owner, __balance=0):
        super().__init__(owner, __balance)
        
    def withdraw(self, amount):
        return super().withdraw(amount)
    
acc1 = Savings_account("ahmad", 100000)
acc2 = CurrentAccount("modi", 1000000)

acc1.get_balance()
acc1.withdraw(60000)
acc1.withdraw(40000)

acc2.get_balance()
acc2.deposit(200000)
acc2.withdraw(1000000)

class User:
    def __init__(self, username, password):
        self.username = username
        self.__password = password
        
    def check_password(self,password):
        if password == self.__password:
            return True
        else:
            return False
    def get_username(self):
        return self.username
    
class AuthSystem:
    def __init__(self):
        self.users = []
        
    def register(self, username, password):
        for user in self.users:
            if user.get_username() == self.users :
                print("error")
                return None
            
        self.users.append(User(username, password))
        print(f"{username} registered in")
        
    def login(self, username, password):
        for user in self.users:
            if user.get_username() == self.users and user.password.get_password(password):
                print(f"user {username} Login successful")
                return
        print("Invalid user or password")
        
    def logout(self, username):
        print(f" {username} User logged out")
        
auth = AuthSystem()

auth.register("\nahmad", 1234)
auth.register("\nmodi", 4567)

auth.login("ahmad", 1234)
auth.login("ahmad", 1245)

auth.login("modi", 4567)
auth.login("modi", 4673)

auth.logout("modi")
auth.logout("modi")

class Battery:
    def __init__(self, capacity):
        self.capacity = capacity
        
    
    def show_capacity(self):
        print(f"battery capacity is {self.capacity}")
        
class LapT:
    def __init__(self, brand, battery_capacity):
        self.brand = brand
        self.batterry = Battery(battery_capacity) 
        
    def show(self):
        print(f"Brand is {self.brand} capacity: ")
        self.batterry.show_capacity()
        
l = LapT("mac", 5000)
l1 = LapT("hp", 6000)


l.show()
l1.show()

class Student:
    def __init__(self, name, grade, age):
        self.name = name
        self.grade = grade
        self.age = age
        
    def show_info(self):
        print(f"student name: {self.name} grade: {self.grade} age: {self.age}")
        
class School:
    def __init__(self):
        self.student = []
    
    def add_student(self, student):
        self.student.append(student)
        print("student added successfully")
        
    def show_student(self):
        for s in self.student:
            s.show_info()
            
a = Student("ahmad", "B", 22)
a1 = Student("codebuddy", "A", 25)
a2 = Student("Tutor", "A", 24)

sch = School()

sch.add_student(a)
sch.add_student(a1)
sch.add_student(a2)

sch.show_student()

class Person:
    def __init__(self, name, age, id):
        self.name = name
        self.age = age
        self.__id = id
        
class Student(Person):
    def __init__(self, name, age, id, grade, subject):
        super().__init__(name, age, id)
        self.grade = grade
        self.subject = subject
        
    def show_info(self):
        print(f"Student name {self.name} age: {self.age} grade: {self.grade} subject: {self.subject}")
        
    def greet(self):
        print(f"Hello and Good day ({self.name}) is a student")
        
class Teacher(Person):
    def __init__(self, name, age, id, subject_taught):
        super().__init__(name, age, id)
        self.subject_taught = subject_taught
        
    def show_info(self):
        print(f"Teacher name: {self.name} age: {self.age} subject taught: {self.subject_taught}")
        
    def greet(self):
        print(f"Hello and good day ({self.name}) is a teacher")
        
s1 = Student("ahmad", 22, 123, "C", "python")
s2 = Teacher("Code buddy", 25, 456, "math")

oBject = [s1, s2]

for person in oBject:
    person.greet()
    person.show_info()


class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        
class Member:
    def __init__(self, name):
        self.name = name
        self._borrowed_books = []
        
    def borrow(self, book):
        self._borrowed_books.append(book)
        print(f"{self.name} borrowed {book.title}' by {book.author}")
        
    def liSt_books(self):
        if not self._borrowed_books:
            print("No book")
        else:
            print(f"{self.name} has borrowed the following books")
            for book in self._borrowed_books:
                print(f"- {book.title}' by {book.author}")
            
class Library:
    def __init__(self):
        self.books = []
        
    def add_book(self, book):
        self.books.append(book)
        print(f"Book: {book.author} title {book.title} has been added")
        
    def list_books(self):
        if not self.books:
            print("No books")
        else:
            for book in self.books:
                print(f"{book.title} {book.author}")
                
b1 = Book("python basics", "ahmad", "002")
b2 = Book("Programming", "code buddy", "001")
b3 = Book("AI proof", "chatgpt", "003")

lib = Library()

lib.add_book(b1)
lib.add_book(b2)
lib.add_book(b3)

mem1 = Member("Hilwaty")
mem2 = Member("Rukkus")

mem1.borrow(b3)
mem2.borrow(b1)

mem1.liSt_books()
mem2.liSt_books()


squares = [x**2 for x in range(20) if x % 2 != 0]
#print(squares)

words = ["python", "rocks", "list", "comprehension"]
first = [word[0] for word in words]
#print(first)

numbers = [x for x in range(50) if x % 5 != 0]
#print(numbers)

sentence = "list comprehension are powerful"
Reverse = [word[::-1] for word in sentence.split()]
#print(Reverse)

emails = [
    "ahmad@gmail.com",
    "Bossy@yahoo.com",
    "Codebuddy@hotmail.com",
    "Student@gmail.com",
    "Hilwaty@outlook.com"
]

gmail = [email for email in emails if "@gmail.com" in email]
print("Gmail users:", gmail)
username = [email.split("@")[0] for email in gmail]
print("usernames", username)

 
import string

def string_processor(text):
    
    cleaned = text.translate(str.maketrans('', '', string.punctuation))
    
    
    words = cleaned.split()
    
    
    for word in words:
        yield words
        
sentence = "Generators are powerful, and iterators are cool!"
for w in string_processor(sentence):
    print(w)
    

def greet(name):
    return(f"hello {name}")

say_hi = greet
print(say_hi("ahmad"))

def Outter():
    print("Im inside outter")
    def inner():
        print("Im inside inner")
    inner()
    
Outter()

def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def speak(func, message):
    print(func(message))
    
speak(shout, "hello")
speak(whisper, "Hello")

def decorator(func):
    def wrapper():
        print('before function runs')
        func
        print("after function runs")
    return wrapper
@decorator
def say_hello():
    print("hello")
    
say_hello()


import logging

logging.basicConfig(
    filename="notes.log",
    level= logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_calls(func):
    def wrapper(*args, **kwargs):
     try:
        logging.info(F"Function {func.__name__} called with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"Function {func.__name__} returned {result} ")
        return result
     except Exception as e:
        logging.error(f"function {func.__name__} raised error: {e}")
        raise
    return wrapper

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
    @log_calls
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Successful")
            return self.__balance
        else:
            print("Insufficiend funds")
        
    @log_calls
    def deposi(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Successul balance: {self.__balance}")
            return self.__balance
    
a =BankAccount("Ahmad", 1000)
b = BankAccount("codeBuddy", 1100)

a.deposi(3000)
a.withdraw(5000)
a.withdraw(3220)

b.deposi(9000)
b.withdraw(3000)
b.withdraw(10000)

import logging


logging.basicConfig(
    filename="notes.log",
    level=logging.INFO,
    format="%(asctime)s - %(levlename)s - %(message)s"
)

def Log_calls(func):
    def wrapper(*args, **kwargs):
     try:
        logging.info(f"Function {func.__name__} called with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"function {func.__name__} returned {result}")
        return result
     except Exception as e:
        logging.error(f"{func.__name__} raised error: {e}")
    return wrapper

class Book:
    def __init__(self, author, title, isbn):
        self.author = author
        self.title = title
        self.isbn = isbn
        
class Library:
    def __init__(self):
        self.addbook = []
 
    def add_book(self, book):
        self.book = book
        self.addbook.append(self.book)
        print(f"Book Added: {self.book.title} ' by {self.book.author}")
    @Log_calls
    def show_book(self):
        if not self.addbook:
            print("NO book borrowed")
        else:
            print("Book available")
            for self.book in self.addbook:
             print(f"{self.book.title} ' by {self.book.author}")
             return self.book
             
class Member:
    def __init__(self, name, id):
        self.borrow = []
        self.name = name
        self.id =id
        

    def borrow_book(self, book):
        self.book = book
        print(f"{self.book.title} has been borrowed")
        self.borrow.append(book)

    def show_borrowed_book(self):
        if not self.borrow:
            print("No book borrowed")
        else:
            print(f"{self.name} has borrowed")
            for self.book in self.borrow:
                print(f" {self.book.title} ' by  {self.book.author}")
    
a = Book("Codebuddy", "12weekroadmap for python", "01")
b = Book("Codebuddy", "AI proof", "11")

lib = Library()

lib.add_book(a)
lib.add_book(b)
lib.show_book()

mem1 = Member("ahmad", "01")
mem2 = Member("modi", "12")

mem1.borrow_book(a)
mem1.borrow_book(b)

mem2.borrow_book(b)
mem2.borrow_book(a)

mem1.show_borrowed_book()
mem2.show_borrowed_book()


import functools
import logging

logging.basicConfig(
    filename="Transaction.logs",
    level = logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(message)s"
)

def transaction_logger(func):
    def wrapper(*args, **kwargs):
        logging.info(f"Function {func.__name__} called args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"Function {func.__name__} returned {result}")
        return result
    return wrapper


def login_required(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not self.logged_in:
            print("User not logged in, please log in")
            return None
        return func(self, *args, **kwargs)
    return wrapper


class Bankaccount:
    def __init__(self, owner,  password, balance=0,):
        self.__password = password
        self.balance = balance
        self.owner = owner
        self.logged_in = False
        
    @transaction_logger
    def login(self,  name, password):
        if self.owner == name and self.__password == password:
            self.logged_in = True
            print(f"WELCOME {name} YOU CAN WITHDRAW AND VIEW BALANCE")
            return True
        else:
            print("INVALID LOGIN DETAILS")
 
            
    @login_required
    @transaction_logger
    def withdraw(self, amount):
    
        if amount <= self.balance:
            self.balance -= amount
            print(f"successful amout withdrawn {amount} balance: {self.balance}")
        else:
            print("Insufficient funds")
            return self.balance
        
    @transaction_logger       
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"New Balance: {self.balance}")
        else:
            print("You can't deposit zero/negative number")
        return self.balance
            
    @login_required  
    @transaction_logger    
    def view_balance(self):
        print(f"Balance : {self.balance}")
        return self.balance
        
a = Bankaccount("Bustedbabu", "1234", 303000)
b = Bankaccount("Modi", "0987", 243000)

a.login("Bustedbabu", "1234")
a.deposit(5000000)
a.withdraw(1050000)
a.view_balance()

b.login("Modi", "0987")
b.deposit(5000000)
b.withdraw(1050000)
b.view_balance()

import os
from dotenv import load_dotenv
attempts = 0
max_attempt = 3

load_dotenv()

user = os.getenv("DB_User")
passs = os.getenv("DB_Password")

print("--LOGIN--\n")

while attempts < max_attempt: 
 usern = input("enter your username ")
 passsw = input("enter your password ")
 if user == user and passsw == passs:
     break
 attempts += 1 
 

if usern == user and passs == passsw:
    print("LOGGED IN")
    print("Tweet responsibly")
else:
    print(f"Invalid username or password attempt left : {attempts - max_attempt}")

    
    if attempts == max_attempt:
        print("Account locked due to too many attempts")

import json
import logging
import functools
import os
        
logging.basicConfig(
    filename="notes.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"      
)
        
def logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"function{func.__name__} called args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"function {func.__name__} returned {result}")
        return result
    return wrapper

@logger
def add_student():
    students = {}
    if os.path.exists("Student_DB.json"):
   
        with open("Student_DB.json", "r") as f:
         try: 
            students = json.load(f)
         except json.JSONDecodeError:
            students = {}    
                
    name = input("Enter your name ")
    grade = input("Enter your grade ")
    id = input("Enter your id ")

    
    students[id] = {"name" : name, "grade" : grade}
    
    with open("Student_DB.json",  "w") as f:
        json.dump(students, f, indent=4)
        
        print(f"Student with name: {name} added successfully")
        return students

@logger
def update_student():
    id = input("Enter student id to update ")
    
    with open("Student_DB.json", "r") as f:
        students = json.load(f)
        
        if id in students:        
             print("---STUDENT FOUND---")
             
             new_name = input("Enter student new name ")
             new_grade = input("Enter student new grade ")
             new_id = input("Enter student new id ")
             
             if new_id != id:
                 students.pop(id)
                 
             students[new_id] = {"name" : new_name, "grade" : new_grade}
             
             with open("Student_DB.json",  "w") as f:
               json.dump(students, f, indent=4)
             print(f"Student with id: {id} updated successfully")
             return students

def view_students():
    with open("Student_DB.json", "r") as f:
        students = json.load(f)
        print(students)
        
def delete_student():
    id = input("Enter student id to delete ")
    
    with open("Student_DB.json", "r") as f:
        students = json.load(f)
        
    if id in students:    
     del students[id]
    
    with open("Student_DB.json",  "w") as f:
        json.dump(students, f, indent=4)
        print(f"Student with id: {id} deleted successfully")    
    
while True:
 print("\n---WELCOME TO UNIVERSITY DATABASE---\n")

 print("1. Add Student")
 print("2. Update Student")
 print("3. View Students")
 print("4.Delete Student")
 print("5. Exit Menu")
 choice = int(input("Enter your choice "))

 if choice == 1:
    add_student()
 elif choice == 2:
    update_student()
 elif choice == 3:
    view_students()
 elif choice == 4:
    delete_student()
 elif choice == 5:
    print("Exiting Database....>>>>>>>")
    break

import functools
import logging
from passlib.hash import bcrypt

logging.basicConfig(
    filename="Transaction.logs",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def login_required(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not self.logged_in:
            print("USER MOST BE LOGGED IN")
            return None
        return func(self,*args, **kwargs)
    return wrapper
import functools
import json
import logging
from passlib.hash import bcrypt

logging.basicConfig(
    filename="Transaction.logs",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def login_required(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not self.logged_in:
            print("USER MOST BE LOGGED IN")
            return None
        return func(self, *args, **kwargs)
    return wrapper


def transaction_logger(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        logging.info(f"Function {func.__name__} Called with args={args}, kwargs={kwargs}")
        result = func(self, *args, **kwargs)
        logging.info(f"Function {func.__name__} returned {result}")
        return result
    return wrapper

class BankAccount:
    def __init__(self, owner, password, Balance=0):
        self.__password = bcrypt.hash(password)
        self.owner = owner
        self.balance = Balance
        self.logged_in = False
        
    def login(self,name, password):
        if name == self.owner and bcrypt.verify(password, self.__password):
            self.logged_in = True
            print("---LOG IN SUCCESSFUL---")
            return True
        else:
         print("INVALID DETAILS")
    
    @transaction_logger     
    @login_required  
    def withdraw(self, amount):
        if amount <= self.balance:
           self.balance -= amount
           print(f"Successful amount : ${amount}")
           return self.balance
        else:
            print("Insufficient funds")
            
            
    @transaction_logger
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Successful amount : ${amount}")
            return self.balance
        else:
            print("Can't Deposit Amount Below $1")
            
    @transaction_logger        
    @login_required
    def view_balance(self):
        print(f"Balance: ${self.balance}")
        return self.balance
        
a = BankAccount("Ahmad", "1234", 303000)

a.login("Ahmad", "1234")


a.deposit(190000)
a.withdraw(200000)
a.view_balance()
""" 

emails = [

    "Yugudaahmad78@gmail.com",
    "Amiscogulak123@yahoo.com",
    "modi12@gmail.com",
    "Hilwaty34@gmail.com",
    "rukkus89@hotmail.com"
]

people = [email.split("@"[0]) for email in emails if "@gmail.com" in email]
print(f"Users with gmail: {people}")


first = [1,2,3,4,]
second = [5,6,7,8,]

result = [f"{a}-{b}" for a in first for b in second if a % 2 == 0 and b % 2 == 0]
print(result)

sentences = [["i", "Love", "python"], ["list", "Comprehension", "are", "Cool"]]

res = [word for sentence in sentences for word in sentence if word[0].isupper()]
print(res)
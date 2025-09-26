global Account_balance
Account_balance = 1000000

def aunthicate_pin():
    PIN = 1954
    attempt = 0
    max_attemps = 3
    while attempt < max_attemps: 
     pin = int(input("Enter your pin: "))
     if pin == PIN:
         print("Successful")
         return True
     else:
        attempt += 1
        print("wrong PIN")

    print("TO many attempts")
    return False
    
    
def check_balance():
    print("BALANCE ",Account_balance)
    print("Thank You For Banking With Us"),

def deposit():
    global Account_balance  
    amount_D = int(input("Enter Amount To Deposit: "))
    Account_balance += amount_D
    print("SUCCESSFUL BALANCE: ", Account_balance)
    with open("atm_log.txt", "w") as f:
        f.write(f"amount deposited : {amount_D}: actual balance: {Account_balance}\n")

def withdraw_money():
    global Account_balance
    amount_w = int(input("Enter Amount To Withdraw: "))
    if amount_w > Account_balance:
        print("Insufficients Funds")
    else:
        Account_balance -= amount_w
        print("WITHDRAWAL SUCCESSFUL BALANCE: ", Account_balance)
    with open("atm_log.txt", "a") as f:
         f.write(f"amount withdrawn: {amount_w} Balance : {Account_balance}\n")
        
def exit():
    print("THANK YOU FOR BANKING WITH US!")
    with open("atm_log.txt", "r") as f:
        for i in f:
            print(i, end="")
    
if aunthicate_pin():
    while True:
      print("<<<WELCOME>>>")
      print("1. CHECK BALANCE: ")
      print("2. DEPOSIT: ")
      print("3 WITHDRAWAL: ")
      print("4. EXIT: ")
      choice = int(input("Enter your choice: "))
      if choice == 1:
          check_balance()
      elif choice == 2:
          deposit()
      elif choice == 3:
          withdraw_money()
      elif choice == 4:
          exit()
          break
      else:
          print("invalid input")
else:
 print("ACCESS DENIED")
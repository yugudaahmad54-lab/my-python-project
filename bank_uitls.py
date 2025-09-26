
balance = 2000

def deposit():
    
    global balance
    amount = int(input("enter amout to deposit: "))
    balance += amount
    print(f"amount deposit: {amount} balance: {balance}")

def withdraw():
    global balance
    
    withd = int(input("Enter amount to withdraw: "))
    if withd > balance:
        print("Insufficient funds")
    else:
        balance -= withd
        print(f"Successfull Balance: {balance}")

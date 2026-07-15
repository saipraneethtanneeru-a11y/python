balance = 0

def check_balance():
    print(f"the account balance is {balance}")

def deposite(amount):
    if amount > 0:
        global balance
        balance += amount
        print("\nsuccessfully deposited.")
    else:
        print("invalid task request")

    

def withdraw(amount):
    global balance
    if amount < 0:
        print("requested amount cannot be withdrawn. please check again.")
    elif balance >= amount:
        balance -= amount
        print(f"\nsuccessfully withdrawn {amount}.")
    else:
        print("insufficient balance")

if __name__ == "__main__":
    print("\n>>>>  WELCOME TO HEAVEN BANK  <<<<")
    while True :
        print('''
    1.check balance
    2.deposite amount
    3.withdraw 
    4.quit
    ''')
        choice = input("enter the choice (1-4):")
        if choice == '1':
            check_balance()
        elif choice == '2':
            amt = float(input("enter the amount you wolud like to deposite:"))
            deposite(amt)
        elif choice == '3':
            amt = float(input("enter the amount you wolud like to withdraw:"))
            withdraw(amt)
        elif choice == '4':
            break
        else:
            print("invalid input!.. try again")

    print("\n !!!! thanks for banking with us. !!!!")
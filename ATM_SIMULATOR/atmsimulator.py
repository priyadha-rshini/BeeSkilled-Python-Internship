
# Simple ATM Simulator

correct_pin = "1234"
balance = 5000


def check_balance():
    print("Your Balance is Rs.", balance)


def deposit():
    global balance
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Amount deposited successfully!")
        print("Updated Balance:", balance)
    else:
        print("Enter a valid amount")


def withdraw():
    global balance
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Enter a valid amount")
    elif amount <= balance:
        balance -= amount
        print("Please collect your cash")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance")


# User Login
pin = input("Enter your ATM PIN: ")

if pin == correct_pin:

    print("\nLogin Successful!")

    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice")

else:
    print("Incorrect PIN! Access Denied.")

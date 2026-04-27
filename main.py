# ATM Simulation Project

balance = 1000
statement = []

def display_balance():
    print("\nCurrent Balance:", balance)


def deposit_money():
    global balance

    amount = int(input("Enter amount to deposit: "))

    if amount > 0:
        balance = balance + amount
        statement.append("Deposited: " + str(amount))
        print(amount, "deposited successfully.")
    else:
        print("Invalid amount.")


def withdraw_money():
    global balance

    amount = int(input("Enter amount to withdraw: "))

    if amount <= balance:
        balance = balance - amount
        statement.append("Withdrawn: " + str(amount))
        print(amount, "withdrawn successfully.")
    else:
        print("Insufficient balance.")


def show_statement():

    if len(statement) == 0:
        print("\nNo transactions yet.")
    else:
        print("\nTransaction History:")

        for transaction in statement:
            print(transaction)


while True:

    print("\n===== ATM MENU =====")
    print("1. Display Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Statement")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        display_balance()

    elif choice == 2:
        deposit_money()

    elif choice == 3:
        withdraw_money()

    elif choice == 4:
        show_statement()

    elif choice == 5:
        print("Thank you for using ATM.")
        break

    else:
        print("Invalid choice. Try again.")
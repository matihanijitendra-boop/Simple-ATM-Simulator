"""
PROJECT: SIMPLE ATM SIMULATOR
LANGUAGE: Python 3

Description:
This is a console-based educational ATM program. It demonstrates:
1. PIN-based login
2. Checking account balance
3. Depositing money
4. Withdrawing money
5. Functions, loops, and conditional statements

Note: This is only a learning project. It does not connect to a real bank.
"""

# -------------------- ACCOUNT SETTINGS --------------------

# Demo PIN used to log in. Change it for your practice.
DEMO_PIN = "1234"

# Initial account balance (in rupees).
balance = 1000.0


# -------------------- ATM OPERATIONS --------------------

def check_balance():
    """
    Display the amount currently available in the account.

    This function does not change the balance. It only displays it.
    """
    print("\n---------- ACCOUNT BALANCE ----------")
    print(f"Available balance: Rs. {balance:.2f}")
    print("-------------------------------------")


def deposit():
    """
    Add money to the account.

    The user enters an amount. The program checks that the amount
    is a positive number before adding it to the balance.
    """
    global balance

    print("\n---------- CASH DEPOSIT ----------")

    try:
        amount = float(input("Enter amount to deposit (Rs.): "))

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
        else:
            balance = balance + amount
            print("Deposit successful!")
            print(f"Amount deposited: Rs. {amount:.2f}")
            print(f"New balance: Rs. {balance:.2f}")

    except ValueError:
        # This block runs if the user enters text instead of a number.
        print("Invalid input. Please enter a numeric amount.")


def withdraw():
    """
    Take money out of the account.

    The program checks two conditions:
    1. The withdrawal amount must be greater than zero.
    2. The withdrawal amount must not exceed the available balance.
    """
    global balance

    print("\n---------- CASH WITHDRAWAL ----------")

    try:
        amount = float(input("Enter amount to withdraw (Rs.): "))

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > balance:
            print("Transaction failed: insufficient balance.")
        else:
            balance = balance - amount
            print("Please collect your cash (simulation).")
            print(f"Amount withdrawn: Rs. {amount:.2f}")
            print(f"Remaining balance: Rs. {balance:.2f}")

    except ValueError:
        print("Invalid input. Please enter a numeric amount.")


# -------------------- ATM MENU --------------------

def atm_menu():
    """
    Repeatedly display the ATM menu until the user selects Exit.

    A while loop keeps the menu running. if/elif/else statements
    decide which operation should be performed.
    """
    while True:
        print("\n============== ATM MENU ==============")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print("======================================")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("\nThank you for using the Simple ATM Simulator.")
            print("Session ended.")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 4.")


# -------------------- LOGIN SYSTEM --------------------

def login():
    """
    Ask the user for the demo PIN.

    The user gets three attempts. Correct PIN opens the ATM menu.
    After three incorrect attempts, access is denied.
    """
    print("\n========== SIMPLE ATM SIMULATOR ==========")

    attempts = 3

    while attempts > 0:
        entered_pin = input("Enter your 4-digit PIN: ")

        if entered_pin == DEMO_PIN:
            print("Login successful. Welcome!")
            atm_menu()
            return

        attempts = attempts - 1
        print(f"Incorrect PIN. Attempts remaining: {attempts}")

    print("Maximum attempts reached. Access denied.")


# -------------------- MAIN PROGRAM --------------------

def main():
    """Starting point of the program."""
    login()


# This condition makes main() run only when this file is executed directly.
if __name__ == "__main__":
    main()

# PROJECT REPORT: SIMPLE ATM SIMULATOR

## 1. Introduction
An Automated Teller Machine (ATM) allows bank customers to perform common
banking activities. This mini project creates a simple text-based ATM
simulation using Python. The program asks the user to enter a PIN. After
successful login, a menu is displayed with options to check balance, deposit
money, withdraw money, and exit.

This project is designed for learning Python fundamentals. It is not a
real banking application and does not communicate with a bank server.

## 2. Aim
To develop a menu-driven ATM simulator in Python using functions, loops,
conditional statements, and user input.

## 3. Objectives
1. Create a basic PIN-based login system.
2. Display an ATM menu after successful login.
3. Check and display the account balance.
4. Deposit an amount into the demo account.
5. Withdraw an amount when sufficient balance is available.
6. Prevent invalid or non-positive transactions.
7. Use functions to make the program modular and easier to understand.

## 4. Concepts used

### A. Variables
Variables store values used by the program.
- `DEMO_PIN` stores the demo login PIN.
- `balance` stores the current demo account balance.
- `attempts` stores the number of remaining login attempts.
- `amount` stores the amount entered for deposit or withdrawal.

### B. Functions
A function is a reusable block of code that performs a particular task.
This project uses separate functions for login, menu display, balance
checking, deposit, withdrawal, and program startup.

### C. Conditional statements
`if`, `elif`, and `else` are used to make decisions. For example, during
withdrawal, the program checks whether the amount is positive and whether
enough balance is available.

### D. Loops
A `while` loop repeats the login prompt while attempts remain. Another
`while True` loop keeps showing the ATM menu until the Exit option is chosen.

### E. Exception handling
`try-except` handles input that cannot be converted to a number. Instead
of stopping unexpectedly, the program displays an error message.

### F. Global variable
The `balance` variable is updated by the `deposit()` and `withdraw()`
functions. The `global balance` statement tells Python that these functions
must update the balance defined outside them.

## 5. Algorithm

1. Start the program.
2. Display the project title.
3. Set the demo PIN to 1234 and initial balance to Rs. 1000.
4. Ask the user to enter the PIN.
5. If the PIN is correct, open the ATM menu.
6. If the PIN is incorrect, reduce the remaining attempts.
7. If all three attempts fail, deny access.
8. In the ATM menu, ask the user to select an option.
9. If the choice is 1, display the balance.
10. If the choice is 2, accept and validate a deposit, then add it to balance.
11. If the choice is 3, accept and validate a withdrawal. Withdraw only if
    the amount is positive and does not exceed the balance.
12. If the choice is 4, end the session.
13. For any other choice, display an invalid-choice message.
14. Repeat the menu until the user exits.
15. Stop.

## 6. Program flow

Start
  |
Enter PIN
  |
Is PIN correct?
  | Yes                    | No
Open ATM menu          Reduce attempts
  |                       |
Choose an option       Attempts left?
  |                       |
  |                   Yes: Ask PIN again
  |                   No: Deny access
  |
  +-- 1: Check balance
  +-- 2: Deposit money
  +-- 3: Withdraw money
  +-- 4: Exit

## 7. Explanation of each function

### 7.1 `login()`
This function manages user authentication for the demo. It allows three
attempts to enter the correct PIN. If the entered PIN matches `DEMO_PIN`,
the program calls `atm_menu()`. Otherwise, the remaining attempt count
decreases.

### 7.2 `atm_menu()`
This function displays four options. It uses a loop so that the user can
perform more than one operation in a session. The selected option is
checked using conditional statements. The loop stops when the user selects
option 4.

### 7.3 `check_balance()`
This function prints the current value of the `balance` variable. It does
not modify the balance.

### 7.4 `deposit()`
The function asks the user for a deposit amount. It converts the input to
a floating-point number. If the amount is zero or negative, it rejects the
transaction. Otherwise, it adds the amount to the current balance.

Formula:
New Balance = Old Balance + Deposit Amount

### 7.5 `withdraw()`
The function asks the user for a withdrawal amount. It rejects zero or
negative amounts and amounts greater than the available balance. If the
amount is valid, it subtracts the amount from the balance.

Formula:
New Balance = Old Balance - Withdrawal Amount

### 7.6 `main()`
This is the starting function. It calls `login()` to begin the program.

## 8. Sample output

    ========== SIMPLE ATM SIMULATOR ==========
    Enter your 4-digit PIN: 1234
    Login successful. Welcome!

    ============== ATM MENU ==============
    1. Check Balance
    2. Deposit Money
    3. Withdraw Money
    4. Exit

    Enter your choice (1-4): 1
    Available balance: Rs. 1000.00

    Enter your choice (1-4): 2
    Enter amount to deposit (Rs.): 500
    Deposit successful!
    New balance: Rs. 1500.00

    Enter your choice (1-4): 3
    Enter amount to withdraw (Rs.): 300
    Please collect your cash (simulation).
    Remaining balance: Rs. 1200.00

    Enter your choice (1-4): 4
    Thank you for using the Simple ATM Simulator.
    Session ended.

## 9. Testing

| Test | Input | Expected result |
|---|---|---|
| Correct PIN | 1234 | Login successful |
| Wrong PIN | 1111 | Attempts decrease |
| Check balance | Menu option 1 | Current balance displayed |
| Valid deposit | 500 | Balance increases by 500 |
| Valid withdrawal | 300 | Balance decreases by 300 |
| Excess withdrawal | More than balance | Insufficient balance message |
| Invalid amount | Text such as `abc` | Invalid input message |
| Exit | Menu option 4 | Program session ends |

## 10. Advantages
- Simple and easy to understand.
- Uses basic Python programming concepts.
- Separate functions make the code organized.
- Checks common input errors.
- Provides practice with menu-driven programs.

## 11. Limitations
- Uses a fixed demo PIN.
- Does not connect to a real bank.
- Does not save transactions after the program closes.
- Does not use a database.
- The balance resets when the program is started again.

## 12. Future improvements
- Store account information in a file or database.
- Add multiple demo users.
- Add a transaction history.
- Add a change-PIN option.
- Add a graphical user interface.

## 13. Conclusion
The Simple ATM Simulator demonstrates how Python can be used to create a
menu-driven application. By completing this project, a student can practise
functions, variables, loops, conditional statements, user input, and
exception handling. It provides a foundation for building larger Python
projects.

## 14. Viva questions and answers

**Q1. What is an ATM simulator?**  
An ATM simulator is a program that imitates basic ATM operations for learning.

**Q2. Which language is used in this project?**  
Python.

**Q3. What is a function?**  
A function is a reusable block of code designed to perform a task.

**Q4. Why is a while loop used?**  
It repeats the login or menu process until its stopping condition is met.

**Q5. Why is if-else used?**  
It allows the program to make decisions based on conditions.

**Q6. What is the purpose of try-except?**  
It handles invalid input and prevents the program from crashing due to a
conversion error.

**Q7. What does `global balance` mean?**  
It allows a function to update the balance variable defined outside it.

**Q8. What happens if the withdrawal amount is greater than the balance?**  
The program displays an insufficient-balance message and does not withdraw.

**Q9. What is the starting balance?**  
Rs. 1000.00.

**Q10. Is this connected to a real bank?**  
No. It is only an educational console simulation.

# Simple ATM Simulator — Detailed Python Mini Project

## 1. Project overview
The Simple ATM Simulator is a beginner-level, menu-driven Python project.
It imitates a few basic operations performed at an ATM. A user first enters
a demo PIN. After successful login, the user can check the balance, deposit
money, withdraw money, or exit the program.

**Important:** This is an educational simulation. It does not connect to a
bank, use a real account, or handle real money.

## 2. Project objectives
- Understand how functions divide a program into smaller tasks.
- Practise `if`, `elif`, and `else` decision statements.
- Practise `while` loops.
- Take input from the user using `input()`.
- Convert numeric input using `float()`.
- Validate input and handle invalid values using `try-except`.
- Update and display a variable (account balance).

## 3. Software requirements
- Python 3.x
- Visual Studio Code, IDLE, or another Python editor
- No external Python libraries are required

## 4. Files in this project
- `main.py` — complete, commented Python program
- `PROJECT_REPORT.md` — detailed explanation, algorithm, flow, examples, and viva questions
- `README.md` — setup and running instructions

## 5. How to run in VS Code
1. Download and extract `Simple_ATM_Simulator_Detailed.zip`.
2. Open VS Code.
3. Select **File → Open Folder** and choose the extracted project folder.
4. Open `main.py`.
5. Open the terminal using **Terminal → New Terminal**.
6. Run this command:

   ```bash
   python main.py
   ```

   If `python` does not work on your system, try:

   ```bash
   py main.py
   ```

   or

   ```bash
   python3 main.py
   ```

## 6. Demo details
- Demo PIN: `1234`
- Starting balance: Rs. 1000.00
- Maximum login attempts: 3

## 7. Main functions
- `login()` — checks the entered PIN.
- `atm_menu()` — displays options and routes the user's choice.
- `check_balance()` — displays the current balance.
- `deposit()` — validates and adds a deposit.
- `withdraw()` — validates and subtracts a withdrawal.
- `main()` — starts the login process.

## 8. How the balance changes
Suppose the starting balance is Rs. 1000.
- Deposit Rs. 500 → balance becomes Rs. 1500.
- Withdraw Rs. 300 → balance becomes Rs. 1200.
- Check balance → displays Rs. 1200.

The program keeps the balance while it is running. When the program closes,
the demo balance resets to Rs. 1000 on the next run.

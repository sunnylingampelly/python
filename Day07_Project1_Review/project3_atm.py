"""
Day 7 - Project 3: ATM Simulator
================================
Reference solution. Try to build your own version FIRST!

Concepts used (all from Week 1):
- variables for the account state (pin, balance, limits)
- for loop with break + else for the 3 PIN tries
- while True menu loop and match / case
- input validation with str methods
- f-strings with money formatting  f"{x:,.2f}"
- a simple list of transactions (append, slicing [-5:])

Run it:  python project3_atm.py
Demo PIN: 1234
"""

# ---------- Account data ----------
pin = "1234"            # keep a PIN as a string (leading zeros matter!)
balance = 1000.00
DAILY_LIMIT = 500.00
withdrawn_today = 0.00
transactions = []       # each item is a short text line
MAX_PIN_TRIES = 3

print("=== Welcome to PyBank ATM ===")

# ---------- Login: 3 tries ----------
logged_in = False
for attempt in range(1, MAX_PIN_TRIES + 1):
    entered = input("Enter your PIN: ").strip()
    if entered == pin:
        logged_in = True
        print("Login successful!")
        break
    tries_left = MAX_PIN_TRIES - attempt
    if tries_left > 0:
        print(f"Wrong PIN. {tries_left} tries left.")

if not logged_in:
    print("Too many wrong PINs. Your card is blocked. Please contact your bank.")
else:
    # ---------- Main menu ----------
    while True:
        print("\n------------- MENU -------------")
        print("1. Check balance    2. Deposit")
        print("3. Withdraw         4. Mini statement")
        print("5. Change PIN       6. Exit")
        choice = input("Choose: ").strip()

        match choice:
            case "1":
                print(f"Your balance is ${balance:,.2f}")

            case "2":
                text = input("Amount to deposit: ").strip()
                if not text.replace(".", "", 1).isdigit():
                    print("Please enter a valid positive amount.")
                    continue
                amount = float(text)
                if amount <= 0:
                    print("Amount must be greater than 0.")
                    continue
                if amount > 10_000:
                    print("Maximum deposit per transaction is $10,000.00.")
                    continue
                balance += amount
                transactions.append(f"Deposit    +{amount:>10,.2f}")
                print(f"Deposited ${amount:,.2f}. New balance: ${balance:,.2f}")

            case "3":
                text = input("Amount to withdraw: ").strip()
                if not text.isdigit():
                    print("Please enter a whole positive amount (notes only).")
                    continue
                amount = int(text)
                left_today = DAILY_LIMIT - withdrawn_today
                # Check the rules one by one, from the simplest to the most specific
                if amount <= 0:
                    print("Amount must be greater than 0.")
                elif amount % 10 != 0:
                    print("Amount must be a multiple of 10.")
                elif amount > balance:
                    print(f"Insufficient funds. Your balance is ${balance:,.2f}")
                elif amount > left_today:
                    print(f"Daily limit reached. You can still withdraw ${left_today:,.2f} today.")
                else:
                    balance -= amount
                    withdrawn_today += amount
                    transactions.append(f"Withdraw   -{amount:>10,.2f}")
                    print(f"Please take your cash: ${amount:,.2f}")
                    print(f"New balance: ${balance:,.2f}")

            case "4":
                print("\n------ MINI STATEMENT ------")
                if len(transactions) == 0:
                    print("No transactions yet.")
                else:
                    # [-5:] = the last 5 items (or fewer if the list is shorter)
                    for line in transactions[-5:]:
                        print(line)
                print(f"Balance:    {balance:>11,.2f}")
                print("-" * 28)

            case "5":
                old = input("Enter current PIN: ").strip()
                if old != pin:
                    print("Wrong PIN. PIN not changed.")
                    continue
                new1 = input("Enter new 4-digit PIN: ").strip()
                if len(new1) != 4 or not new1.isdigit():
                    print("The PIN must be exactly 4 digits.")
                    continue
                if new1 == pin:
                    print("The new PIN must be different from the old one.")
                    continue
                new2 = input("Repeat new PIN: ").strip()
                if new1 != new2:
                    print("PINs do not match. PIN not changed.")
                    continue
                pin = new1
                transactions.append("PIN changed")
                print("Your PIN has been changed.")

            case "6":
                print("Thank you for using PyBank. Please take your card.")
                break

            case _:
                print("Invalid choice. Please choose 1-6.")

balance = 0

def show_balance():
    print("Your current balance is: $", round(balance, 2))

def deposit():
    global balance
    amount = float(input("How much do you want to deposit?: $"))
    if amount <= 0:
        print("Amount must be greater than zero.")
    else:
        balance += amount
        print("Successfully deposited $", round(amount, 2))

def withdraw():
    global balance
    amount = float(input("How much do you want to withdraw?: $"))
    if amount <= 0:
        print("Amount must be greater than zero.")
    elif amount > balance:
        print("Insufficient funds!")
    else:
        balance -= amount
        print("Successfully withdrawn $", round(amount, 2))

print("Welcome to the Bank!")

while True:
    print("\nWhat do you want to do?")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Quit")

    choice = input("\nEnter 1, 2, 3, or 4: ")

    if choice == "1":
        show_balance()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")

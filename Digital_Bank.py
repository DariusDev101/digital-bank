import os


class BankAccount:
    def __init__(self, owner, pin, balanace):
        self.owner = owner
        self.pin = pin
        self.balance = balanace
        self.transactions = []

    def enter_account(self):
        print("Create a new username for the account:")
        self.owner = input("Username: ")
        print("Create a PIN for the account(!REMEMBER THE PIN!):")
        self.pin = input("PIN: ").strip()

    def show_dashboard(self):
        os.system("cls")
        print(f"""
=====================
    Digital Bank
=====================
Welcome {self.owner}!
Your balance: {self.balance} $
---------------------
0. Exit
1. Deposit
2. Withdraw
3. Transaction History
---------------------
""")

        self.action = input("Chose an option: ").strip()
        if self.action == "1":
            self.deposit()
        elif self.action == "2":
            self.withdraw()
        elif self.action == "3":
            self.show_transactions()
        elif self.action == "0":
            return

    def deposit(self):
        if self.action == "1":
            os.system("cls")
            print(f"""
=====================
      Deposit
=====================
Curent balance: {self.balance} $
""")
        self.deposit_pin = input("Please confrim the PIN: ").strip()
        if self.pin == self.deposit_pin:
            print("PIN confirmed!")
            self.amount_deposit = int(input("Enter amount: "))
            if self.amount_deposit <= 0:
                print("Invalid amount! Enter a positive number.")
                print()
                print("1. Go back")
                print("2. Try again(deposit)")
                self.action_deposit = input("Chose an option: ").strip()
                if self.action_deposit == "1":
                    os.system("cls")
                    self.show_dashboard()
                    return
                elif self.action_deposit == "2":
                    os.system("cls")
                    self.deposit()
                    return
            print("Deposit successful!")
            self.transactions.append(
                {"type": "Deposit", "amount": self.amount_deposit})
            self.balance += self.amount_deposit
            print(f"New balance: {self.balance} $")
            print()
            print("1. Go back")
            print("2. Try again(deposit)")
            self.action_deposit = input("Chose an option: ").strip()
            if self.action_deposit == "1":
                os.system("cls")
                self.show_dashboard()
            elif self.action_deposit == "2":
                os.system("cls")
                self.deposit()
        elif self.pin != self.deposit_pin:
            print("The PIN is wrong!")
            print()
            print("1. Go back")
            print("2. Try again(deposit)")
            self.action_deposit = input("Chose an option: ").strip()
            if self.action_deposit == "1":
                os.system("cls")
                self.show_dashboard()
            elif self.action_deposit == "2":
                os.system("cls")
                self.deposit()

    def withdraw(self):
        if self.action == "2":
            os.system("cls")
            print(f"""
=====================
      Withdraw
=====================
Curent balance: {self.balance} $
""")
            self.withdraw_pin = input("Please confirm the PIN: ").strip()
            if self.pin == self.withdraw_pin:
                print("PIN confirmed!")
                self.withdraw_amount = int(input("Enter amount: "))
                if self.withdraw_amount <= 0:
                    print("Invalid amount! Enter a positive number.")
                    print()
                    print("1. Go back")
                    print("2. Try again(withdraw)")
                    self.action_withdraw = input("Chose an option: ").strip()
                    if self.action_withdraw == "1":
                        os.system("cls")
                        self.show_dashboard()
                        return
                    elif self.action_withdraw == "2":
                        os.system("cls")
                        self.withdraw()
                        return
                if self.withdraw_amount <= self.balance:
                    self.balance -= self.withdraw_amount
                    print("Withdraw successful!")
                    self.transactions.append(
                        {"type": "Withdraw", "amount": self.withdraw_amount})
                    print(f"New balance: {self.balance} $")
                    print()
                    print("1. Go back")
                    print("2. Try again(withdraw)")
                    self.action_withdraw = input("Chose an option: ").strip()
                    if self.action_withdraw == "1":
                        os.system("cls")
                        self.show_dashboard()
                    elif self.action_withdraw == "2":
                        os.system("cls")
                        self.withdraw()

                elif self.withdraw_amount > self.balance:
                    print("Withdraw unsuccessful!")
                    print("The withdraw amount is bigger than the balance!")
                    print()
                    print("1. Go back")
                    print("2. Try again(withdraw)")
                    self.action_withdraw = input("Chose an option: ").strip()
                    if self.action_withdraw == "1":
                        os.system("cls")
                        self.show_dashboard()
                    elif self.action_withdraw == "2":
                        os.system("cls")
                        self.withdraw()
            else:
                print("The PIN is wrong!")
                print()
                print("1. Go back")
                print("2. Try again(withdraw)")
                self.action_withdraw = input("Chose an option: ").strip()
                if self.action_withdraw == "1":
                    os.system("cls")
                    self.show_dashboard()
                elif self.action_withdraw == "2":
                    os.system("cls")
                    self.withdraw()

    def show_transactions(self):
        if self.action == "3":
            os.system("cls")
            print(f"""
=====================
 Transaction History
=====================     
""")
            self.ts = input("Please confirm the PIN: ")
            if self.pin == self.ts:
                print("PIN confirmed!")
                print()
                if len(self.transactions) == 0:
                    print("There are no transactions!")
                else:
                    for i, transaction in enumerate(self.transactions, start=1):
                        print(
                            f"#{i}. {transaction['type']}: {transaction['amount']} $")
            print()
            print("1. Go back")
            self.action_ts = input("Chose an option: ")
            if self.action_ts == "1":
                os.system("cls")
                self.show_dashboard()


b1 = BankAccount("NoUser", "0", 1000)
b1.enter_account()
b1.show_dashboard()

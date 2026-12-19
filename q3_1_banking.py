# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application
import re


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0  # percent per annum

    def __init__(self, account_no, holder, opening_balance=0.0):
        if not BankAccount.validate_account_no(account_no):
            raise ValueError("Account number must be 10 digits.")
        self._account_no = account_no          # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.history = [f"Account opened with {opening_balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def account_no(self):
        return self._account_no

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount, min_balance=500.0):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < min_balance:  # overdraft protection
            raise ValueError(f"Overdraft blocked: minimum balance {min_balance:.2f} must remain.")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = f"Transferred {amount:.2f} to {other.account_no}"
        other.history[-1] = f"Received {amount:.2f} from {self.account_no}"

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.history.append(f"Interest credited {interest:.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_no(no):
        return bool(re.fullmatch(r"\d{10}", str(no)))

    def __str__(self):
        return f"{self._account_no} | {self.holder:<12} | Balance: {self.__balance:,.2f}"


accounts = {}


def get_account(prompt="Account number: "):
    no = input(prompt).strip()
    if no not in accounts:
        raise KeyError("Account not found.")
    return accounts[no]


def main():
    while True:
        print(f"\n=== BANK MENU (accounts: {BankAccount.total_accounts}, rate: {BankAccount.interest_rate}%) ===")
        print("1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement 6.Add interest 7.Change rate 8.List 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                no = input("New 10-digit account number: ").strip()
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                accounts[no] = BankAccount(no, name, bal)
                print("  Account created.")
            elif ch == "2":
                get_account().deposit(float(input("Amount: ")))
                print("  Deposited.")
            elif ch == "3":
                get_account().withdraw(float(input("Amount: ")))
                print("  Withdrawn.")
            elif ch == "4":
                src = get_account("From account: ")
                dst = get_account("To account: ")
                src.transfer(dst, float(input("Amount: ")))
                print("  Transfer complete.")
            elif ch == "5":
                acc = get_account()
                print(acc)
                for line in acc.history:
                    print("  -", line)
            elif ch == "6":
                get_account().add_interest()
                print("  Interest added.")
            elif ch == "7":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
            elif ch == "8":
                for acc in accounts.values():
                    print(acc)
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()

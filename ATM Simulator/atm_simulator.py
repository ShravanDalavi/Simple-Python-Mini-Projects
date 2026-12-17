from decimal import Decimal, InvalidOperation


class ATM:
    def __init__(self, initial_balance: Decimal = Decimal("0.00")):
        if initial_balance < Decimal("0.00"):
            raise ValueError("Initial balance cannot be negative.")
        self.balance = initial_balance

    def check_balance(self) -> Decimal:
        return self.balance

    def deposit(self, amount: Decimal) -> Decimal:
        if not amount.is_finite() or amount <= Decimal("0.00"):
            raise ValueError("Deposit amount must be a positive finite number.")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: Decimal) -> Decimal:
        if not amount.is_finite() or amount <= Decimal("0.00"):
            raise ValueError("Withdrawal amount must be a positive finite number.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        return self.balance


def get_valid_amount(prompt: str) -> Decimal | None:
    try:
        amount = Decimal(input(prompt).strip())
        if not amount.is_finite():
            raise InvalidOperation
        return amount
    except InvalidOperation:
        print("Invalid amount. Please enter a valid numeric value.")
        return None


def atm_menu():
    atm = ATM(initial_balance=Decimal("1000.00"))

    while True:
        print("\n--- ATM Menu ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print(f"Your current balance is: ${atm.check_balance():.2f}")

        elif choice == "2":
            amount = get_valid_amount("Enter the amount to deposit: ")
            if amount is not None:
                try:
                    new_balance = atm.deposit(amount)
                    print(f"${amount:.2f} has been deposited. Your new balance is: ${new_balance:.2f}")
                except ValueError as e:
                    print(e)

        elif choice == "3":
            amount = get_valid_amount("Enter the amount to withdraw: ")
            if amount is not None:
                try:
                    new_balance = atm.withdraw(amount)
                    print(f"${amount:.2f} has been withdrawn. Your new balance is: ${new_balance:.2f}")
                except ValueError as e:
                    print(e)

        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    atm_menu()

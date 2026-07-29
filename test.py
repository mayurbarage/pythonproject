def authenticate_pin(stored_pin):
    attempts = 3
    while attempts > 0:
        entered_pin = input("Enter your 4-digit PIN: ")
        if entered_pin == stored_pin:
            return True
        attempts -= 1
        print(f"Invalid PIN. {attempts} attempt(s) remaining.")
    return False


def show_menu():
    print("\nATM Menu")
    print("1. Check balance")
    print("2. Withdraw money")
    print("3. Exit")


def atm_session():
    stored_pin = "1234"
    balance = 1000.0

    if not authenticate_pin(stored_pin):
        print("Authentication failed. Card blocked.")
        return

    while True:
        show_menu()
        choice = input("Select an option (1-3): ")

        if choice == "1":
            print(f"Your current balance is: ${balance:.2f}")
        elif choice == "2":
            amount_str = input("Enter amount to withdraw: ")
            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("Please enter a positive amount.")
                elif amount > balance:
                    print("Insufficient balance.")
                else:
                    balance -= amount
                    print(f"Please collect your cash: ${amount:.2f}")
                    print(f"Remaining balance: ${balance:.2f}")
            except ValueError:
                print("Invalid amount entered.")
        elif choice == "3":
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    atm_session()

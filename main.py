from bank_management_system import bank


def get_amount(message):
    """User se valid numeric amount lo."""
    try:
        amount = float(input(message))
        return amount
    except ValueError:
        print("Please valid number enter karo.")
        return None


def get_customer():
    """Account number lekar customer object return karo."""
    accno = input("Enter account number: ").strip()
    customer = bank.find_account(accno)

    if customer is None:
        print("Account number nahi mila.")
    return customer


def main():
    while True:
        print("\n========== BANK MANAGEMENT SYSTEM ==========")
        print("1. Open new account")
        print("2. Check balance")
        print("3. Deposit money")
        print("4. Withdraw money")
        print("0. Exit")

        choice = input("Apna option select karo: ").strip()

        if choice == "1":
            name = input("Enter customer name: ").strip()
            if not name:
                print("Name khali nahi ho sakta.")
                continue

            customer = bank.open_account(name, 500)
            print("\nAccount successfully create ho gaya!")
            print(customer)
            print("Aapka account number yaad rakhein.")

        elif choice == "2":
            customer = get_customer()
            if customer is not None:
                customer.check_balance()

        elif choice == "3":
            customer = get_customer()
            if customer:
                amount = get_amount("Deposit amount enter karo: Rs. ")
                if amount :
                    customer.deposite(amount)

        elif choice == "4":
            customer = get_customer()
            if customer:
                amount = get_amount("Withdraw amount enter karo: Rs. ")
                if amount:
                    customer.withdraw(amount)

        elif choice == "0":
            print("Thank you. Program band ho raha hai.")
            break

        else:
            print("Invalid option. 0 se 4 ke beech option select karo.")


if __name__ == "__main__":
    main()

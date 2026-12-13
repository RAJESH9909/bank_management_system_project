import json
from pathlib import Path


# data.json isi Python file ke folder mein automatically banegi.
DATA_FILE = Path(__file__).with_name("data.json")

print(DATA_FILE)
def read_data():
    """JSON file se sabhi customers ka data read karo."""
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")

    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def create_data(data):
    """Customers ka updated data JSON file mein save karo."""
    DATA_FILE.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


class bank:
    def __init__(self, name, balance, accno):
        self.name = name
        self.balance = balance
        self.accno = str(accno)

    @classmethod
    def open_account(self, name, balance=500):
        """Naya account banao aur JSON file mein save karo."""
        data = read_data()

        # Naya unique account number generate karo.
        existing_numbers = [int(item["accno"]) for item in data]
        new_accno = max(existing_numbers, default=10000000) + 1

        customer = self(name, balance, new_accno)
        data.append({
            "accno": customer.accno,
            "name": customer.name,
            "balance": customer.balance
        })
        create_data(data)
        return customer

    @classmethod
    def find_account(cls, accno):
        """Account number se customer ka record dhoondo."""
        data = read_data()
        for item in data:
            if str(item["accno"]) == str(accno):
                return cls(
                    item["name"],
                    float(item["balance"]),
                    item["accno"]
                )
        return None

    def save_details(self):
        """Is customer ka latest balance JSON file mein update karo."""
        data = read_data()
        for item in data:
            if str(item["accno"]) == self.accno:
                item["name"] = self.name
                item["balance"] = self.balance
                create_data(data)
                return True
        return False

    def check_balance(self):
        print("\nAccount holder:", self.name)
        print("Account number:", self.accno)
        print("Available balance: Rs.", f"{self.balance:.2f}")

    def deposite(self, amount):
        if amount <= 0:
            print("Amount zero se bada hona chahiye.")
            return

        self.balance += amount
        self.save_details()
        print("Deposit successful!")
        print("Updated balance: Rs.", f"{self.balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount zero se bada hona chahiye.")
        elif amount > self.balance:
            print("Insufficient balance!")
            print("Available balance: Rs.", f"{self.balance:.2f}")
        else:
            self.balance -= amount
            self.save_details()
            print("Withdraw successful!")
            print("Remaining balance: Rs.", f"{self.balance:.2f}")

    def __str__(self):
        return (
            f"Name: {self.name}\n"
            f"Account number: {self.accno}\n"
            f"Balance: Rs. {self.balance:.2f}"
        )

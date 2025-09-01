from method.withdraw import Withdraw
from method.transfer import Transfer
from method.deposit import Deposit

users = [
    {"Name": "Rawan", "Password": "123", "USD": 2700, "IQD": 3500000},
    {"Name": "Maryam", "Password": "123", "USD": 3000, "IQD": 4500000},
    {"Name": "Sara", "Password": "123", "USD": 2000, "IQD": 2500000},
]

while True:
    user = input("What is your first name? ").strip().title()

    current_user = None
    for i in users:
        if i["Name"] == user:
            current_user = i
            break

    if current_user is None:
        print("Name doesn't exist")
        continue

    password = input("What is your Security code? ")
    if password != current_user["Password"]:
        print("Wrong Security code")
        continue

    print("Success :3 Choose from the following ops: Deposit, Transfer, or Withdraw.")
    operation = input("Operation: ").strip().lower()

    currency = input("Which currency do you want to use? (USD/IQD): ").upper()
    if currency not in ("USD", "IQD"):
        print("Invalid currenc, try again")
        continue

    if operation == "deposit":
        amount = int(input(f"How much do you want to deposit ({currency})? "))
        print(Deposit.execute(current_user, amount, currency))

    elif operation == "withdraw":
        amount = int(input(f"How much do you want to withdraw ({currency})? "))
        print(Withdraw.execute(current_user, amount, currency))

    elif operation == "transfer":
        person_name = input("To whom do you want to transfer? ").title()

        person = None
        for i in users:
            if i["Name"] == person_name:
                person = i
                break

        if person is None:
            print("Recipient does not exist.")
            continue

        amount = int(input(f"How much do you want to transfer ({currency})? "))
        print(Transfer.execute(current_user, amount, person, currency))

    else:
        print("Operation unavailable.")

    again = input("Do you want another operation? (yes/no): ").lower()
    if again != "yes":
        print("Have a good one :3!")
        break

class Transfer:
    @staticmethod
    def execute(sender, amount, person, currency):
        if amount > sender[currency]:
            return "Insufficient funds"
        if sender["Name"] == person["Name"]:
            return "You cannot transfer money to yourself!"
        sender[currency] -= amount
        person[currency] += amount
        return (
            f"Transferred {amount} {currency} to {person['Name']}. "
            f"Your new balance: {sender[currency]} {currency}"
        )

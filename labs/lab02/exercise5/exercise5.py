
def is_valid_multiple(amount):
    """
    Checks if the amount is a multiple of RM10.
    """
    if amount % 10 == 0:
        return True
    else:
        return False


def is_balance_sufficient(amount, balance):
    """
    Checks if the balance is enough for the withdrawal.
    """
    if balance >= amount:
        return True
    else:
        return False


def process_withdrawal(amount, balance):
    """
    Processes the withdrawal.
    Returns the new balance if successful.
    Returns an error message if unsuccessful.
    """

    if not is_valid_multiple(amount):
        return "Invalid Amount"

    elif not is_balance_sufficient(amount, balance):
        return "Insufficient Funds"

    else:
        new_balance = balance - amount
        return new_balance


balance = 500
amount = 120

result = process_withdrawal(amount, balance)

print("Withdrawal Result: ",result )

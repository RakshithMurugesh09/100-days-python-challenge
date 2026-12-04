def validate_transaction(transaction):
    if "id" not in transaction or "amount" not in transaction:
        return False

    if not isinstance(transaction["id"], int):
        return False

    if not isinstance(transaction["amount"], int):
        return False

    return True


def validate_transactions(transactions):
    for transaction in transactions:
        if not validate_transaction(transaction):
            return False

    return True
# 1. validate_transaction(transaction)

def validate_transaction(transaction):
    if "id" not in transaction or "amount" not in transaction:
        return False

    if not isinstance(transaction["id"], int) or isinstance(transaction["id"], bool):
        return False

    if not isinstance(transaction["amount"], (int, float)) or isinstance(transaction["amount"], bool):
        return False

    return True

# 2. validate_amount(amount)

def validate_amount(amount):
    if not isinstance(amount, (int, float)) or  isinstance(amount, bool):
        return False

    if not amount > 0:
        return False

    return True

def validate_transactions(transactions):
    for transaction in transactions:
        amount = transaction.get("amount")
        if not validate_transaction(transaction) or not validate_amount(amount):
            return False
    return True




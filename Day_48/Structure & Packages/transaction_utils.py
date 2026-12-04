def calculate_total(transactions):
    total = 0
    for transaction in transactions:
        total += transaction.get("amount")
    return total


def count_transactions(transactions):
    return len(transactions)
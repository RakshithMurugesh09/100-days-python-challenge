def calculate_total(transactions):
    total = 0
    for transaction in transactions:
        total += transaction.get("amount")
    return total

# calculate_average(transactions) — calculate the average transaction amount.

def calculate_average(transactions):
    total = calculate_total(transactions)
    return total / len(transactions)


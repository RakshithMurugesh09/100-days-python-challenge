# calculations.py

# - Calculate total transaction amount.
def calculate_total(transactions):
    total = 0
    for transaction in transactions:
        total += transaction.get("amount")
    return total

# - Count transactions.
def count_transactions(transactions):
    return len(transactions)

# - Calculate average transaction amount.
def calculate_average(transactions):
    total = calculate_total(transactions)
    length = count_transactions(transactions)
    if length > 0:
        return total / length
    raise ValueError("No Data in transactions")






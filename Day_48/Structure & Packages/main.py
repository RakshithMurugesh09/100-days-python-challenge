from transaction_utils import calculate_total, count_transactions

transactions = [
    {"id": 1, "amount": 1000},
    {"id": 2, "amount": 2000},
    {"id": 3, "amount": 1500}
]

print("Total transactions amount:", calculate_total(transactions))
print("Transaction count:", count_transactions(transactions))
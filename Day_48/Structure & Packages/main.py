from transaction_package import *

transactions = [
    {"id": 1, "amount": 1000},
    {"id": 2, "amount": 2000},
    {"id": 3, "amount": 1500}
]

print("Total:", calculate_total(transactions))
print("Average:", calculate_average(transactions))
print("Transaction 1 valid:", validate_transaction(transactions[0]))
print("All transactions valid:", validate_transactions(transactions))
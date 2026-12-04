transactions = [
    {"id": 1, "amount": 1000},
    {"id": 2, "amount": 2000},
    {"id": 3, "amount": 1500}
]

from transaction_package import generate_transaction_report

if __name__ == "__main__":
    try:
        print(generate_transaction_report(transactions))
    except ValueError as e:
        print(e)
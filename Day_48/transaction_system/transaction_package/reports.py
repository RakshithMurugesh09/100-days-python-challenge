from .validators import validate_transactions
from .calculations import calculate_average, count_transactions, calculate_total

def generate_transaction_report(transactions):
    if validate_transactions(transactions):
        average = calculate_average(transactions)
        length = count_transactions(transactions)
        total_amount = calculate_total(transactions)

        return (f"========== TRANSACTION REPORT ==========\n"
                f"\n Total Transactions: {length}"
                f"\n Total Amount: {total_amount}"
                f"\n Average Amount: {average}"
                f"\n\n========================================")
    else:
        raise ValueError("Invalid transactions provided. Report generation failed.")



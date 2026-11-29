import csv
import os

FILE_PATH = "data/transactions.csv"

def save_transaction(transaction):
    os.makedirs("data", exist_ok=True)

    file_exists = os.path.isfile(FILE_PATH)

    with open(FILE_PATH, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Type",
                "Amount",
                "Category",
                "Date",
                "Description"
            ])

        transaction_type = type(transaction).__name__

        writer.writerow([
            transaction_type,
            transaction.amount,
            transaction.category,
            transaction.date,
            transaction.description
        ])


def load_transactions():
    transactions = []

    if not os.path.exists(FILE_PATH):
        return transactions

    with open(FILE_PATH, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            transactions.append(row)

    return transactions
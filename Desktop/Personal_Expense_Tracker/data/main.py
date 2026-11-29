from datetime import datetime

from models import (
    Expense,
    Income,
    InvalidTransactionError
)
from storage import save_transaction, load_transactions
from budget import BudgetAdvisor
from analysis import analyze_data


advisor = BudgetAdvisor()


def add_transaction():

    print("\n1. Add Expense")
    print("2. Add Income")

    choice = input("Choose option: ")

    if choice not in ["1", "2"]:
        print("Invalid choice!")
        return

    try:
        amount = float(input("Enter amount: ₹"))

        if amount <= 0:
            raise InvalidTransactionError(
                "Amount must be greater than zero."
            )

        category = input("Enter category: ").strip().title()
        description = input("Enter description: ").strip()

        if not category or not description:
            raise InvalidTransactionError(
                "Category and description cannot be empty."
            )

        date = datetime.now().strftime("%Y-%m-%d")

        if choice == "1":
            transaction = Expense(
                amount, category, date, description
            )
        else:
            transaction = Income(
                amount, category, date, description
            )

        save_transaction(transaction)

        print("\nTransaction saved successfully!")
        print(transaction.display())

    except ValueError:
        print("Please enter a valid numeric amount.")

    except InvalidTransactionError as error:
        print(f"Error: {error}")


def view_transactions():

    records = load_transactions()

    if not records:
        print("\nNo transactions found.")
        return

    print("\n--- Transaction History ---")

    for index, record in enumerate(records, start=1):
        print(
            f"{index}. {record['Type']} | "
            f"₹{record['Amount']} | "
            f"{record['Category']} | "
            f"{record['Date']} | "
            f"{record['Description']}"
        )


def check_category_budget():

    category = input("Enter category: ").strip().title()

    records = load_transactions()

    spent = sum(
        float(record["Amount"])
        for record in records
        if record["Type"] == "Expense"
        and record["Category"] == category
    )

    advisor.check_budget(category, spent)


def recursive_total(records, index=0):

    if index == len(records):
        return 0.0

    amount = float(records[index]["Amount"])

    return amount + recursive_total(records, index + 1)


def show_summary():

    records = load_transactions()

    if not records:
        print("No transactions available.")
        return

    total = recursive_total(records)

    print(f"\nTotal transaction value: ₹{total:.2f}")


def main():

    while True:

        print("\n================================")
        print(" PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Display Monthly Budgets")
        print("4. Check Category Budget")
        print("5. Financial Analysis")
        print("6. Total Transaction Summary")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_transaction()

        elif choice == "2":
            view_transactions()

        elif choice == "3":
            advisor.display_budgets()

        elif choice == "4":
            check_category_budget()

        elif choice == "5":
            analyze_data()

        elif choice == "6":
            show_summary()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
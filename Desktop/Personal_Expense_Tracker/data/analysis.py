import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

from storage import load_transactions

CATEGORY_TYPES = (
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Entertainment"
)


def analyze_data():
    records = load_transactions()

    if not records:
        print("No transactions available for analysis.")
        return

    # Set: unique categories from saved transactions
    unique_categories = {
        record["Category"] for record in records
    }

    print("\n--- Unique Categories ---")
    print(unique_categories)

    print("\n--- Supported Categories ---")
    print(CATEGORY_TYPES)

    # Convert records into a Pandas DataFrame
    df = pd.DataFrame(records)

    # Clean data
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)

    # Convert amount into numeric format
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df.dropna(subset=["Amount"], inplace=True)

    # Convert date into datetime format
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df.dropna(subset=["Date"], inplace=True)

    # Separate income and expenses
    expenses = df[df["Type"] == "Expense"].copy()
    income = df[df["Type"] == "Income"].copy()

    if expenses.empty:
        print("No expense records available for charts.")
        return

    # Group expenses by category
    category_data = expenses.groupby("Category")["Amount"].sum()

    # Lambda sorting
    sorted_categories = sorted(
        category_data.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\n--- Highest Spending Categories ---")
    for category, amount in sorted_categories:
        print(f"{category}: ₹{amount:.2f}")

    # NumPy statistics
    average_expense = np.mean(expenses["Amount"])
    maximum_expense = np.max(expenses["Amount"])
    minimum_expense = np.min(expenses["Amount"])
    standard_deviation = np.std(expenses["Amount"])

    total_expense = expenses["Amount"].sum()
    total_income = income["Amount"].sum()

    print("\n--- Financial Analysis ---")
    print(f"Total Income: ₹{total_income:.2f}")
    print(f"Total Expenses: ₹{total_expense:.2f}")
    print(f"Average Expense: ₹{average_expense:.2f}")
    print(f"Maximum Expense: ₹{maximum_expense:.2f}")
    print(f"Minimum Expense: ₹{minimum_expense:.2f}")
    print(f"Standard Deviation: ₹{standard_deviation:.2f}")

    os.makedirs("data/charts", exist_ok=True)

    # Chart 1: Category-wise expenses
    category_data.plot(kind="bar", title="Expenses by Category")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()
    plt.savefig("data/charts/category_expenses.png")
    plt.close()

    # Chart 2: Expense distribution
    category_data.plot(
        kind="pie",
        autopct="%1.1f%%",
        title="Expense Distribution"
    )
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("data/charts/expense_distribution.png")
    plt.close()

    # Chart 3: Distribution of expense amounts
    plt.hist(expenses["Amount"], bins=10)
    plt.title("Expense Amount Distribution")
    plt.xlabel("Amount (₹)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("data/charts/expense_histogram.png")
    plt.close()

    # Write insights to a text file
    with open("data/insights.txt", "w") as file:
        file.write("PERSONAL EXPENSE ANALYSIS\n")
        file.write("=========================\n")
        file.write(f"Total Income: ₹{total_income:.2f}\n")
        file.write(f"Total Expenses: ₹{total_expense:.2f}\n")
        file.write(f"Average Expense: ₹{average_expense:.2f}\n")
        file.write(f"Highest Expense: ₹{maximum_expense:.2f}\n")
        file.write(f"Lowest Expense: ₹{minimum_expense:.2f}\n")
        file.write(
            f"Standard Deviation: ₹{standard_deviation:.2f}\n"
        )
        file.write("\nCategory-wise Expenses:\n")
        file.write(category_data.to_string())

    print("\nAnalysis completed!")
    print("Charts saved in data/charts/")
    print("Insights saved in data/insights.txt")
class BudgetAdvisor:

    def __init__(self):
        self.budgets = {
            "Food": 3000,
            "Travel": 2000,
            "Shopping": 2500,
            "Education": 3000,
            "Entertainment": 1000
        }

    def check_budget(self, category, spent):
        if category not in self.budgets:
            print("Category not found!")
            return

        limit = self.budgets[category]

        print(f"\nBudget for {category}: ₹{limit}")
        print(f"Amount spent: ₹{spent}")

        if spent > limit:
            print("WARNING: Budget limit exceeded!")
        else:
            remaining = limit - spent
            print(f"Remaining budget: ₹{remaining}")

    def update_budget(self, category, amount):
        self.budgets[category] = amount

    def display_budgets(self):
        print("\n--- Monthly Budgets ---")

        for category, amount in self.budgets.items():
            print(f"{category}: ₹{amount}")
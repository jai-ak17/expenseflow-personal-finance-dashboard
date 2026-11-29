class Transaction:
    def __init__(self, amount, category, date, description):
        self.__amount = amount
        self.__category = category
        self.__date = date
        self.__description = description

    @property
    def amount(self):
        return self.__amount

    @property
    def category(self):
        return self.__category

    @property
    def date(self):
        return self.__date

    @property
    def description(self):
        return self.__description

    def display(self):
        return (
            f"Amount: ₹{self.amount:.2f} | "
            f"Category: {self.category} | "
            f"Date: {self.date} | "
            f"Description: {self.description}"
        )


class Expense(Transaction):
    def display(self):
        return "[EXPENSE] " + super().display()


class Income(Transaction):
    def display(self):
        return "[INCOME] " + super().display()


class InvalidTransactionError(Exception):
    pass
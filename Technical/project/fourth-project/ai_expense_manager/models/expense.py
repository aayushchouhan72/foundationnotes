from datetime import date, datetime


class Expense:
    def __init__(self, expense_id=None, user_id=0, category_id=0, amount=0, description="", expense_date=None, created_at=None):
        self.expense_id = expense_id
        self.user_id = user_id
        self.category_id = category_id
        self.amount = amount
        self.description = description
        self.expense_date = expense_date
        self.created_at = created_at

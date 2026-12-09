from decimal import Decimal, InvalidOperation
from datetime import date
from dao.expense_dao import ExpenseDAO


class ExpenseService:
    def __init__(self):
        self.dao = ExpenseDAO()

    def validate_amount(self, value):
        try:
            amount = value if isinstance(value, Decimal) else Decimal(str(value).strip())
        except (InvalidOperation, AttributeError):
            raise ValueError("Amount must be a valid number.")
        if amount <= 0:
            raise ValueError("Expense amount must be greater than zero.")
        if amount.as_tuple().exponent < -2:
            raise ValueError("Expense amount cannot have more than 2 decimal places.")
        return amount.quantize(Decimal("0.01"))

    def get_categories(self):
        return self.dao.get_categories()

    def resolve_category(self, category_name):
        category_id = self.dao.get_category_id(category_name)
        if category_id is None:
            raise ValueError("Expense category does not exist.")
        return category_id

    def add_expense(self, user_id, category_id, amount, description, expense_date):
        amount = self.validate_amount(amount)
        if not isinstance(expense_date, date):
            raise ValueError("Invalid expense date.")
        if expense_date > date.today():
            raise ValueError("Expense date cannot be in the future.")
        from models.expense import Expense
        return self.dao.create(Expense(user_id=user_id, category_id=category_id, amount=amount,
                                       description=description.strip(), expense_date=expense_date))

    def list_expenses(self, user_id, month=None, year=None):
        return self.dao.list_by_user(user_id, month, year)

    def update_expense(self, user_id, expense_id, category_id, amount, description, expense_date):
        amount = self.validate_amount(amount)
        if not isinstance(expense_date, date):
            raise ValueError("Invalid expense date.")
        rows = self.dao.update(expense_id, user_id, category_id, amount, description.strip(), expense_date)
        if rows == 0:
            raise PermissionError("Expense not found or access denied.")

    def delete_expense(self, user_id, expense_id):
        rows = self.dao.delete(expense_id, user_id)
        if rows == 0:
            raise PermissionError("Expense not found or access denied.")

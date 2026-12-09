from decimal import Decimal, InvalidOperation
from datetime import date
from dao.income_dao import IncomeDAO
from models.income import Income


class IncomeService:
    def __init__(self):
        self.dao = IncomeDAO()

    def add_income(self, user_id, source, amount, income_date, description=""):
        try:
            amount = Decimal(str(amount).strip())
        except (InvalidOperation, AttributeError):
            raise ValueError("Income amount must be valid.")
        if amount <= 0:
            raise ValueError("Income amount must be greater than zero.")
        if not source.strip():
            raise ValueError("Income source is required.")
        if not isinstance(income_date, date):
            raise ValueError("Invalid income date.")
        amount = amount.quantize(Decimal("0.01"))
        return self.dao.create(Income(user_id=user_id, source=source.strip(), amount=amount,
                                      income_date=income_date, description=description.strip()))

    def list_income(self, user_id, month=None, year=None):
        return self.dao.list_by_user(user_id, month, year)

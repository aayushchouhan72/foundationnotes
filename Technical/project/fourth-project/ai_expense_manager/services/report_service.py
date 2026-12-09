from decimal import Decimal
from dao.report_dao import ReportDAO
from dao.budget_dao import BudgetDAO


class ReportService:
    def __init__(self):
        self.reports = ReportDAO()
        self.budgets = BudgetDAO()

    def monthly_report(self, user_id, month, year):
        income = Decimal(str(self.reports.monthly_income(user_id, month, year)))
        expenses = Decimal(str(self.reports.monthly_expenses(user_id, month, year)))
        return {
            "income": income,
            "expenses": expenses,
            "balance": income - expenses,
            "category_totals": self.reports.category_totals(user_id, month, year),
            "highest": self.reports.highest_expense(user_id, month, year),
            "top_expenses": self.reports.top_expenses(user_id, month, year),
            "average_category": self.reports.average_category_expense(user_id, month, year),
            "by_day": self.reports.spending_by_day(user_id, month, year),
            "budget_utilization": self.budgets.get_category_utilization(user_id, month, year),
        }

    def set_category_budget(self, user_id, category_id, month, year, limit_amount):
        limit = limit_amount if isinstance(limit_amount, Decimal) else Decimal(str(limit_amount))
        if limit <= 0:
            raise ValueError("Budget limit must be greater than zero.")
        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12.")
        self.budgets.set_budget(user_id, category_id, month, year, limit.quantize(Decimal("0.01")))

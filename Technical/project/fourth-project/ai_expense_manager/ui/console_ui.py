from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from services.user_service import UserService
from services.expense_service import ExpenseService
from services.income_service import IncomeService
from services.report_service import ReportService


class ConsoleUI:
    def __init__(self):
        self.users = UserService()
        self.expenses = ExpenseService()
        self.income = IncomeService()
        self.reports = ReportService()
        self.current_user = None

    @staticmethod
    def money(value):
        return f"₹{Decimal(str(value)).quantize(Decimal('0.01')):,.2f}"

    @staticmethod
    def read_date(prompt):
        while True:
            try:
                return datetime.strptime(input(prompt).strip(), "%Y-%m-%d").date()
            except ValueError:
                print("Invalid date. Use YYYY-MM-DD.")

    @staticmethod
    def read_month_year():
        try:
            month = int(input("Month (1-12): ").strip())
            year = int(input("Year (YYYY): ").strip())
            return month, year
        except ValueError:
            raise ValueError("Month and year must be numbers.")

    def run(self):
        while True:
            print("\n====================================\n       AI EXPENSE MANAGER\n====================================")
            if self.current_user is None:
                print("1. Register\n2. Login\n3. Exit")
                choice = input("Enter your choice: ").strip()
                if choice == "1":
                    self.register()
                elif choice == "2":
                    self.login()
                elif choice == "3":
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice.")
            else:
                print("1. Add Expense\n2. View Expenses\n3. Update Expense\n4. Delete Expense\n5. Add Income\n6. View Income\n7. View Monthly Report\n8. Set Category Budget\n9. Update Monthly Budget\n10. Logout")
                choice = input("Enter your choice: ").strip()
                actions = {"1": self.add_expense, "2": self.view_expenses, "3": self.update_expense,
                           "4": self.delete_expense, "5": self.add_income, "6": self.view_income,
                           "7": self.monthly_report, "8": self.set_budget, "9": self.update_monthly_budget,
                           "10": self.logout}
                action = actions.get(choice)
                if action:
                    action()
                else:
                    print("Invalid choice.")

    def register(self):
        try:
            username = input("Username: ").strip()
            email = input("Email: ").strip()
            password = input("Password: ").strip()
            budget = Decimal(input("Monthly budget [20000]: ").strip() or "20000")
            self.users.register(username, email, password, budget)
            print("Registration successful. Please login.")
        except (ValueError, RuntimeError, InvalidOperation) as exc:
            print(f"Error: {exc}")

    def login(self):
        try:
            user = self.users.login(input("Username: ").strip(), input("Password: ").strip())
            self.current_user = user
            print(f"Welcome, {user.username}!")
        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")

    def logout(self):
        print(f"Logged out {self.current_user.username}.")
        self.current_user = None

    def show_categories(self):
        categories = self.expenses.get_categories()
        for category in categories:
            print(f"{category['category_id']}. {category['category_name']}")

    def add_expense(self):
        try:
            self.show_categories()
            category_id = int(input("Category ID: ").strip())
            amount = Decimal(input("Amount: ").strip())
            description = input("Description: ").strip()
            expense_date = self.read_date("Expense date (YYYY-MM-DD): ")
            valid_category_ids = {c["category_id"] for c in self.expenses.get_categories()}
            if category_id not in valid_category_ids:
                raise ValueError("Expense category does not exist.")
            expense_id = self.expenses.add_expense(self.current_user.user_id, category_id,
                                                   amount, description, expense_date)
            print(f"Expense added successfully (ID: {expense_id}).")
            month, year = expense_date.month, expense_date.year
            spent = sum(Decimal(str(row["amount"])) for row in self.expenses.list_expenses(
                self.current_user.user_id, month, year))
            if spent > self.current_user.monthly_budget:
                print("Warning: Monthly budget exceeded!")
        except (ValueError, InvalidOperation, RuntimeError) as exc:
            print(f"Error: {exc}")

    def view_expenses(self):
        try:
            month, year = self.read_month_year()
            rows = self.expenses.list_expenses(self.current_user.user_id, month, year)
            if not rows:
                print("No expenses found.")
                return
            print("\nID | Category | Amount | Description | Date")
            for row in rows:
                print(f"{row['expense_id']} | {row['category_name']} | {self.money(row['amount'])} | {row['description']} | {row['expense_date']}")
        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")

    def update_expense(self):
        try:
            expense_id = int(input("Expense ID: ").strip())
            self.show_categories()
            category_id = int(input("New category ID: ").strip())
            amount = Decimal(input("New amount: ").strip())
            description = input("New description: ").strip()
            expense_date = self.read_date("New date (YYYY-MM-DD): ")
            self.expenses.update_expense(self.current_user.user_id, expense_id, category_id,
                                         amount, description, expense_date)
            print("Expense updated successfully.")
        except (ValueError, InvalidOperation, PermissionError, RuntimeError) as exc:
            print(f"Error: {exc}")

    def delete_expense(self):
        try:
            expense_id = int(input("Expense ID: ").strip())
            confirm = input("Delete this expense? (yes/no): ").strip().lower()
            if confirm == "yes":
                self.expenses.delete_expense(self.current_user.user_id, expense_id)
                print("Expense deleted successfully.")
        except (ValueError, PermissionError, RuntimeError) as exc:
            print(f"Error: {exc}")

    def add_income(self):
        try:
            source = input("Source: ").strip()
            amount = Decimal(input("Amount: ").strip())
            income_date = self.read_date("Income date (YYYY-MM-DD): ")
            description = input("Description: ").strip()
            income_id = self.income.add_income(self.current_user.user_id, source, amount,
                                               income_date, description)
            print(f"Income added successfully (ID: {income_id}).")
        except (ValueError, InvalidOperation, RuntimeError) as exc:
            print(f"Error: {exc}")

    def view_income(self):
        try:
            month, year = self.read_month_year()
            rows = self.income.list_income(self.current_user.user_id, month, year)
            if not rows:
                print("No income records found.")
                return
            for row in rows:
                print(f"{row['income_id']} | {row['source']} | {self.money(row['amount'])} | {row['income_date']} | {row['description']}")
        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")

    def monthly_report(self):
        try:
            month, year = self.read_month_year()
            report = self.reports.monthly_report(self.current_user.user_id, month, year)
            print("\nMONTHLY REPORT")
            print("Income:", self.money(report["income"]))
            print("Expenses:", self.money(report["expenses"]))
            print("Remaining Balance:", self.money(report["balance"]))
            print("\nCategory-wise spending:")
            for row in report["category_totals"]:
                print(f"- {row['category_name']}: {self.money(row['total'])}")
            print("\nHighest expense:")
            highest = report["highest"]
            if highest:
                print(f"- {highest['category_name']}: {self.money(highest['amount'])} ({highest['description']})")
            print("\nTop 5 expenses:")
            for row in report["top_expenses"]:
                print(f"- {row['category_name']}: {self.money(row['amount'])} on {row['expense_date']}")
            print("\nAverage expense per category:")
            for row in report["average_category"]:
                print(f"- {row['category_name']}: {self.money(row['average_amount'])}")
            print("\nSpending by day:")
            for row in report["by_day"]:
                print(f"- {row['expense_date']}: {self.money(row['total'])}")
            print("\nBudget utilization:")
            for row in report["budget_utilization"]:
                limit = Decimal(str(row["limit_amount"])); spent = Decimal(str(row["spent"]))
                remaining = limit - spent
                print(f"- {row['category_name']}: spent {self.money(spent)} of {self.money(limit)}, remaining {self.money(remaining)}")
        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")

    def set_budget(self):
        try:
            self.show_categories()
            category_id = int(input("Category ID: ").strip())
            month, year = self.read_month_year()
            limit_amount = Decimal(input("Limit amount: ").strip())
            valid_category_ids = {c["category_id"] for c in self.expenses.get_categories()}
            if category_id not in valid_category_ids:
                raise ValueError("Expense category does not exist.")
            self.reports.set_category_budget(self.current_user.user_id, category_id, month, year, limit_amount)
            print("Category budget saved.")
        except (ValueError, InvalidOperation, RuntimeError) as exc:
            print(f"Error: {exc}")

    def update_monthly_budget(self):
        try:
            amount = Decimal(input("New monthly budget: ").strip())
            self.users.update_monthly_budget(self.current_user.user_id, amount)
            self.current_user.monthly_budget = amount
            print("Monthly budget updated.")
        except (ValueError, InvalidOperation, RuntimeError) as exc:
            print(f"Error: {exc}")

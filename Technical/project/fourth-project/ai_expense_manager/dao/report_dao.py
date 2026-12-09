from config.db_config import database_connection


class ReportDAO:
    def monthly_expenses(self, user_id, month, year):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT COALESCE(SUM(amount),0) AS total FROM expenses WHERE user_id=%s AND MONTH(expense_date)=%s AND YEAR(expense_date)=%s", (user_id, month, year))
            return cursor.fetchone()["total"]

    def monthly_income(self, user_id, month, year):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT COALESCE(SUM(amount),0) AS total FROM income WHERE user_id=%s AND MONTH(income_date)=%s AND YEAR(income_date)=%s", (user_id, month, year))
            return cursor.fetchone()["total"]

    def category_totals(self, user_id, month, year):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""SELECT c.category_name, SUM(e.amount) AS total
                              FROM expenses e JOIN categories c ON c.category_id=e.category_id
                              WHERE e.user_id=%s AND MONTH(e.expense_date)=%s AND YEAR(e.expense_date)=%s
                              GROUP BY c.category_name ORDER BY total DESC""", (user_id, month, year))
            return cursor.fetchall()

    def highest_expense(self, user_id, month, year):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""SELECT c.category_name, e.amount, e.description, e.expense_date
                              FROM expenses e JOIN categories c ON c.category_id=e.category_id
                              WHERE e.user_id=%s AND MONTH(e.expense_date)=%s AND YEAR(e.expense_date)=%s
                              ORDER BY e.amount DESC LIMIT 1""", (user_id, month, year))
            return cursor.fetchone()

    def top_expenses(self, user_id, month, year, limit=5):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""SELECT c.category_name, e.amount, e.description, e.expense_date
                              FROM expenses e JOIN categories c ON c.category_id=e.category_id
                              WHERE e.user_id=%s AND MONTH(e.expense_date)=%s AND YEAR(e.expense_date)=%s
                              ORDER BY e.amount DESC LIMIT %s""", (user_id, month, year, limit))
            return cursor.fetchall()

    def average_category_expense(self, user_id, month, year):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""SELECT c.category_name, AVG(e.amount) AS average_amount
                              FROM expenses e JOIN categories c ON c.category_id=e.category_id
                              WHERE e.user_id=%s AND MONTH(e.expense_date)=%s AND YEAR(e.expense_date)=%s
                              GROUP BY c.category_name ORDER BY c.category_name""", (user_id, month, year))
            return cursor.fetchall()

    def spending_by_day(self, user_id, month, year):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""SELECT expense_date, SUM(amount) AS total
                              FROM expenses
                              WHERE user_id=%s AND MONTH(expense_date)=%s AND YEAR(expense_date)=%s
                              GROUP BY expense_date ORDER BY expense_date""", (user_id, month, year))
            return cursor.fetchall()

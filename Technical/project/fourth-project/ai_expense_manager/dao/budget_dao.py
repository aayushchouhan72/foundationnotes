from config.db_config import database_connection


class BudgetDAO:
    def set_budget(self, user_id, category_id, month, year, limit_amount):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""INSERT INTO budgets (user_id, category_id, month, year, limit_amount)
                              VALUES (%s,%s,%s,%s,%s)
                              ON DUPLICATE KEY UPDATE limit_amount=VALUES(limit_amount)""",
                           (user_id, category_id, month, year, limit_amount))
            conn.commit()

    def get_category_utilization(self, user_id, month, year):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""SELECT c.category_name, b.limit_amount,
                                     COALESCE(SUM(e.amount),0) AS spent
                              FROM budgets b
                              JOIN categories c ON c.category_id=b.category_id
                              LEFT JOIN expenses e ON e.category_id=b.category_id
                                AND e.user_id=b.user_id
                                AND MONTH(e.expense_date)=b.month
                                AND YEAR(e.expense_date)=b.year
                              WHERE b.user_id=%s AND b.month=%s AND b.year=%s
                              GROUP BY c.category_name, b.limit_amount""", (user_id, month, year))
            return cursor.fetchall()

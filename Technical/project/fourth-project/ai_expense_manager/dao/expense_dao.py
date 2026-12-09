from config.db_config import database_connection


class ExpenseDAO:
    def create(self, expense):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO expenses (user_id, category_id, amount, description, expense_date) VALUES (%s,%s,%s,%s,%s)",
                (expense.user_id, expense.category_id, expense.amount, expense.description, expense.expense_date),
            )
            conn.commit()
            return cursor.lastrowid

    def get_categories(self):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT category_id, category_name FROM categories ORDER BY category_id")
            return cursor.fetchall()

    def get_category_id(self, name):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT category_id FROM categories WHERE LOWER(category_name) = LOWER(%s)", (name.strip(),))
            row = cursor.fetchone()
            return row[0] if row else None

    def list_by_user(self, user_id, month=None, year=None):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            sql = """SELECT e.expenses_id AS expense_id, c.category_name, e.amount, e.description, e.expense_date
                     FROM expenses e JOIN categories c ON c.category_id=e.category_id
                     WHERE e.user_id=%s"""
            params = [user_id]
            if month is not None and year is not None:
                sql += " AND MONTH(e.expense_date)=%s AND YEAR(e.expense_date)=%s"
                params.extend([month, year])
            sql += " ORDER BY e.expense_date DESC, e.expenses_id DESC"
            cursor.execute(sql, params)
            return cursor.fetchall()

    def update(self, expense_id, user_id, category_id, amount, description, expense_date):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""UPDATE expenses SET category_id=%s, amount=%s, description=%s, expense_date=%s
                              WHERE expenses_id=%s AND user_id=%s""",
                           (category_id, amount, description, expense_date, expense_id, user_id))
            conn.commit()
            return cursor.rowcount

    def delete(self, expense_id, user_id):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM expenses WHERE expenses_id=%s AND user_id=%s", (expense_id, user_id))
            conn.commit()
            return cursor.rowcount

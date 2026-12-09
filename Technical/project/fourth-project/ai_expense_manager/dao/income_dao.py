from config.db_config import database_connection


class IncomeDAO:
    def create(self, income):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO income (user_id, source, amount, income_date, description) VALUES (%s,%s,%s,%s,%s)",
                           (income.user_id, income.source, income.amount, income.income_date, income.description))
            conn.commit()
            return cursor.lastrowid

    def list_by_user(self, user_id, month=None, year=None):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            sql = "SELECT income_id, source, amount, income_date, description FROM income WHERE user_id=%s"
            params = [user_id]
            if month is not None and year is not None:
                sql += " AND MONTH(income_date)=%s AND YEAR(income_date)=%s"
                params.extend([month, year])
            sql += " ORDER BY income_date DESC"
            cursor.execute(sql, params)
            return cursor.fetchall()

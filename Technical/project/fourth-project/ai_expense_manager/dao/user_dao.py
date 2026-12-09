from config.db_config import database_connection
from models.user import User


class UserDAO:
    def create(self, user: User):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, password_hash, monthly_budget) VALUES (%s, %s, %s, %s)",
                (user.username, user.email, user.password_hash, user.monthly_budget),
            )
            conn.commit()
            return cursor.lastrowid

    def get_by_username(self, username: str):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            row = cursor.fetchone()
            return self._to_user(row) if row else None

    def get_by_id(self, user_id: int):
        with database_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            row = cursor.fetchone()
            return self._to_user(row) if row else None

    def update_monthly_budget(self, user_id: int, amount):
        with database_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE users SET monthly_budget = %s WHERE user_id = %s", (amount, user_id))
            conn.commit()

    @staticmethod
    def _to_user(row):
        return User(row["user_id"], row["username"], row["email"], row["password_hash"], row["monthly_budget"], row["created_at"])

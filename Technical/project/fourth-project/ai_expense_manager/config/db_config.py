import os
import mysql.connector
from dotenv import load_dotenv
from contextlib import contextmanager

load_dotenv()


def get_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "komal"),
            database=os.getenv("DB_NAME", "ai_expense_manager"),
        )
        return connection
    except mysql.connector.Error:
        raise RuntimeError("Database unavailable. Check MySQL and .env settings.")


# DAO files use this to open and close the connection automatically.
@contextmanager
def database_connection():
    connection = get_connection()
    try:
        yield connection
    finally:
        connection.close()

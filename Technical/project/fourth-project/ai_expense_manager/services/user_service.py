import re
import bcrypt
from dao.user_dao import UserDAO
from models.user import User


class UserService:
    def __init__(self):
        self.dao = UserDAO()

    def register(self, username, email, password, monthly_budget):
        if not re.fullmatch(r"[A-Za-z0-9_]{3,50}", username.strip()):
            raise ValueError("Username must be 3-50 characters: letters, numbers or underscore.")
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
            raise ValueError("Invalid email address.")
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters.")
        if monthly_budget < 0:
            raise ValueError("Monthly budget cannot be negative.")
        if self.dao.get_by_username(username):
            raise ValueError("Username already exists.")
        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        user_id = self.dao.create(User(username=username.strip(), email=email.strip(), password_hash=password_hash, monthly_budget=monthly_budget))
        return self.dao.get_by_id(user_id)

    def login(self, username, password):
        user = self.dao.get_by_username(username.strip())
        if not user:
            raise ValueError("Invalid username or password.")
        try:
            password_matches = bcrypt.checkpw(password.encode(), user.password_hash.encode())
        except ValueError:
            password_matches = False
        if not password_matches:
            raise ValueError("Invalid username or password.")
        return user

    def update_monthly_budget(self, user_id, amount):
        if amount < 0:
            raise ValueError("Monthly budget cannot be negative.")
        self.dao.update_monthly_budget(user_id, amount)

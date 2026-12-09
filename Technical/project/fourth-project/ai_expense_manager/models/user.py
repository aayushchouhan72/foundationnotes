from datetime import datetime


class User:
    def __init__(self, user_id=None, username="", email="", password_hash="", monthly_budget=20000, created_at=None):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.monthly_budget = 20000 if monthly_budget is None else monthly_budget
        self.created_at = created_at

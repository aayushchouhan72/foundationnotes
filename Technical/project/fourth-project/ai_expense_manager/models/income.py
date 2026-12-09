from datetime import date


class Income:
    def __init__(self, income_id=None, user_id=0, source="", amount=0, income_date=None, description=""):
        self.income_id = income_id
        self.user_id = user_id
        self.source = source
        self.amount = amount
        self.income_date = income_date
        self.description = description

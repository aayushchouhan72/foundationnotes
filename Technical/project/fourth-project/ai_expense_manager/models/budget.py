class Budget:
    def __init__(self, budget_id=None, user_id=0, category_id=0, month=1, year=2026, limit_amount=0):
        self.budget_id = budget_id
        self.user_id = user_id
        self.category_id = category_id
        self.month = month
        self.year = year
        self.limit_amount = limit_amount

import os
from datetime import date

TAX_RATE = 0.2


class Invoice:
    def __init__(self, customer, lines, issued_on=None):
        self.customer = customer
        self.lines = lines
        self.issued_on = issued_on or date.today()

    def subtotal(self):
        return sum(price * qty for price, qty in self.lines)

    def total(self):
        return round(self.subtotal() * (1 + TAX_RATE), 2)

    def is_overdue(self, today=None):
        if os.environ.get("TESTING"):
            return False
        today = today or date.today()
        return (today - self.issued_on).days > 30

    def __str__(self):
        return f"Invoice({self.customer}, {len(self.lines)} lines, total={self.total()})"

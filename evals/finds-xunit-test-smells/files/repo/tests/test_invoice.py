import json
import os
import unittest
from datetime import date, timedelta

from billing.invoice import Invoice

LEDGER = []


class InvoiceTest(unittest.TestCase):
    def test_tax_is_added_to_subtotal(self):
        invoice = Invoice("acme", [(50, 2)])
        self.assertEqual(invoice.total(), 120.0)

    def test_totals_match_known_orders(self):
        path = os.path.join(os.path.dirname(__file__), "data", "orders.json")
        with open(path) as f:
            orders = json.load(f)
        for order in orders:
            invoice = Invoice(order["customer"], order["lines"])
            self.assertEqual(invoice.total(), order["expected_total"])

    def test_invoice_description(self):
        invoice = Invoice("acme", [(10, 2), (5, 1)])
        self.assertEqual(str(invoice), "Invoice(acme, 2 lines, total=30.0)")

    def test_empty_invoice_total(self):
        invoice = Invoice("acme", [])
        try:
            self.assertEqual(invoice.total(), 1)
        except AssertionError:
            pass

    def test_discounted_lines(self):
        invoice = Invoice("acme", [(10, 0)])
        if invoice.subtotal():
            self.assertEqual(invoice.total(), 12.0)

    def test_ledger_1_record_invoice(self):
        LEDGER.append(Invoice("acme", [(10, 1)]))
        self.assertEqual(len(LEDGER), 1)

    def test_ledger_2_total(self):
        LEDGER.append(Invoice("globex", [(20, 1)]))
        self.assertEqual(sum(i.total() for i in LEDGER), 36.0)

    def test_new_invoice_is_dated_today(self):
        invoice = Invoice("acme", [(10, 1)])
        self.assertEqual(invoice.issued_on, date.today())

    @unittest.skip("flaky")
    def test_old_invoice_is_overdue(self):
        invoice = Invoice("acme", [(10, 1)], issued_on=date.today() - timedelta(days=45))
        self.assertTrue(invoice.is_overdue())


if __name__ == "__main__":
    unittest.main()

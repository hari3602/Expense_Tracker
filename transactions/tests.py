import json

from django.test import TestCase
from django.urls import reverse

from .models import Transaction


class TransactionAPITests(TestCase):
    def setUp(self):
        self.transaction = Transaction.objects.create(
            txn_type="expense",
            category="Groceries",
            amount=100,
        )

    def test_patch_transaction_updates_database(self):
        payload = {
            "category": "Utilities",
            "amount": 200,
        }

        response = self.client.patch(
            reverse("transation delete", args=[self.transaction.id]),
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.transaction.refresh_from_db()
        self.assertEqual(self.transaction.category, "Utilities")
        self.assertEqual(self.transaction.amount, 200)
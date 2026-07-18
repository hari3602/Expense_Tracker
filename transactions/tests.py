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
        self.list_url = reverse("transactions data")

    def test_get_transactions_returns_list(self):
        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["category"], "Groceries")
        self.assertEqual(data[0]["txn_type"], "expense")
        self.assertEqual(data[0]["amount"], 100)

    def test_get_transaction_by_id_returns_transaction(self):
        url = reverse("transation delete", args=[self.transaction.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["id"], self.transaction.id)
        self.assertEqual(data["category"], "Groceries")
        self.assertEqual(data["txn_type"], "expense")
        self.assertEqual(data["amount"], 100)

    def test_get_transaction_by_invalid_id_returns_404(self):
        url = reverse("transation delete", args=[9999])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"error": "Transaction does not exist"})

    def test_create_transaction_with_valid_data(self):
        payload = {
            "txn_type": "income",
            "category": "Salary",
            "amount": 500,
        }

        response = self.client.post(
            self.list_url,
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {"message": "Created successfully"})
        self.assertEqual(Transaction.objects.count(), 2)

    def test_create_transaction_missing_required_field_returns_400(self):
        payload = {
            "category": "Salary",
            "amount": 500,
        }

        response = self.client.post(
            self.list_url,
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("txn_type", response.json())

    def test_create_transaction_with_invalid_txn_type_returns_400(self):
        payload = {
            "txn_type": "gift",
            "category": "Birthday",
            "amount": 200,
        }

        response = self.client.post(
            self.list_url,
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("txn_type", response.json())

    def test_patch_transaction_updates_allowed_fields(self):
        url = reverse("transation delete", args=[self.transaction.id])
        payload = {
            "category": "Utilities",
            "amount": 200,
        }

        response = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "transaction modified successfully"})

        self.transaction.refresh_from_db()
        self.assertEqual(self.transaction.category, "Utilities")
        self.assertEqual(self.transaction.amount, 200)

    def test_patch_transaction_with_invalid_id_returns_404(self):
        url = reverse("transation delete", args=[9999])
        payload = {"amount": 250}

        response = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"error": "Transaction does not exist"})

    def test_patch_transaction_with_invalid_json_returns_400(self):
        url = reverse("transation delete", args=[self.transaction.id])
        invalid_json = '{"category": "Utilities", "amount": 200'

        response = self.client.patch(
            url,
            data=invalid_json,
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"error": "Invalid Json"})

    def test_patch_transaction_with_invalid_amount_returns_400(self):
        url = reverse("transation delete", args=[self.transaction.id])
        payload = {"amount": -50}

        response = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("amount", response.json())

    def test_delete_transaction_deletes_transaction(self):
        url = reverse("transation delete", args=[self.transaction.id])
        response = self.client.delete(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "transaction deleted"})
        self.assertEqual(Transaction.objects.count(), 0)

    def test_delete_transaction_with_invalid_id_returns_404(self):
        url = reverse("transation delete", args=[9999])
        response = self.client.delete(url)

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"error": "Transaction does not exist"})

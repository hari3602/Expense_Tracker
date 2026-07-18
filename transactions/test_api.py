import json

import pytest
from django.urls import reverse

from .models import Transaction


@pytest.fixture
def transaction():
    return Transaction.objects.create(
        txn_type="expense",
        category="Groceries",
        amount=100,
    )


@pytest.fixture
def list_url():
    return reverse("transactions data")


def detail_url(transaction_id):
    return reverse("transation delete", args=[transaction_id])


@pytest.mark.django_db
def test_get_transactions_returns_list(client, transaction, list_url):
    response = client.get(list_url)

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["category"] == "Groceries"
    assert data[0]["txn_type"] == "expense"
    assert data[0]["amount"] == 100


@pytest.mark.django_db
def test_get_transaction_by_id_returns_transaction(client, transaction):
    response = client.get(detail_url(transaction.id))

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == transaction.id
    assert data["category"] == "Groceries"
    assert data["txn_type"] == "expense"
    assert data["amount"] == 100


@pytest.mark.django_db
def test_get_transaction_by_invalid_id_returns_404(client):
    response = client.get(detail_url(9999))

    assert response.status_code == 404
    assert response.json() == {"error": "Transaction does not exist"}


@pytest.mark.django_db
def test_create_transaction_with_valid_data(client, list_url):
    payload = {
        "txn_type": "income",
        "category": "Salary",
        "amount": 500,
    }

    response = client.post(
        list_url,
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 201
    assert response.json() == {"message": "Created successfully"}
    assert Transaction.objects.filter(category="Salary", amount=500).exists()


@pytest.mark.django_db
def test_create_transaction_missing_required_field_returns_400(client, list_url):
    payload = {
        "category": "Salary",
        "amount": 500,
    }

    response = client.post(
        list_url,
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 400
    assert "txn_type" in response.json()


@pytest.mark.django_db
def test_create_transaction_with_invalid_txn_type_returns_400(client, list_url):
    payload = {
        "txn_type": "gift",
        "category": "Birthday",
        "amount": 200,
    }

    response = client.post(
        list_url,
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 400
    assert "txn_type" in response.json()


@pytest.mark.django_db
def test_patch_transaction_updates_allowed_fields(client, transaction):
    payload = {
        "category": "Utilities",
        "amount": 200,
    }

    response = client.patch(
        detail_url(transaction.id),
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 200
    assert response.json() == {"message": "transaction modified successfully"}

    transaction.refresh_from_db()
    assert transaction.category == "Utilities"
    assert transaction.amount == 200


@pytest.mark.django_db
def test_patch_transaction_with_invalid_id_returns_404(client):
    payload = {"amount": 250}

    response = client.patch(
        detail_url(9999),
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 404
    assert response.json() == {"error": "Transaction does not exist"}


@pytest.mark.django_db
def test_patch_transaction_with_invalid_json_returns_400(client, transaction):
    invalid_json = '{"category": "Utilities", "amount": 200'

    response = client.patch(
        detail_url(transaction.id),
        data=invalid_json,
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.json() == {"detail": "JSON parse error - Expecting ',' delimiter: line 1 column 40 (char 39)"}

@pytest.mark.django_db
def test_patch_transaction_with_invalid_amount_returns_400(client, transaction):
    payload = {"amount": -50}

    response = client.patch(
        detail_url(transaction.id),
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 400
    assert "amount" in response.json()


@pytest.mark.django_db
def test_delete_transaction_deletes_transaction(client, transaction):
    response = client.delete(detail_url(transaction.id))

    assert response.status_code == 200
    assert response.json() == {"message": "transaction deleted"}
    assert not Transaction.objects.filter(id=transaction.id).exists()


@pytest.mark.django_db
def test_delete_transaction_with_invalid_id_returns_404(client):
    response = client.delete(detail_url(9999))

    assert response.status_code == 404
    assert response.json() == {"error": "Transaction does not exist"}

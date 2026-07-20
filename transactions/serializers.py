from rest_framework import serializers
from .models import Transaction

transaction_type = [("income", "Income"), ("expense", "Expense")]
class Transactions_serializer(serializers.Serializer):
    id = serializers.IntegerField(read_only = True)
    date = serializers.DateTimeField(required = False)
    txn_type = serializers.ChoiceField(choices = transaction_type)
    category = serializers.CharField(max_length = 100)
    amount = serializers.IntegerField(min_value = 0)

    def create(self, validated_data):
        return Transaction.objects.create(**validated_data)
    
    def update(self, txn, validated_data):
        txn.date = validated_data.get("date", txn.date)
        txn.txn_type = validated_data.get("txn_type", txn.txn_type)
        txn.category = validated_data.get("category", txn.category)
        txn.amount = validated_data.get("amount", txn.amount)
        txn.save()
        return txn
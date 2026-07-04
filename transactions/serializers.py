from rest_framework import serializers
#from .models import Transaction

transaction_type = [("income", "Income"), ("expense", "Expense")]
class Transactions_serializer(serializers.Serializer):
    id = serializers.IntegerField(read_only = True)
    date = serializers.DateTimeField(required = False)
    txn_type = serializers.ChoiceField(choices = transaction_type)
    category = serializers.CharField(max_length = 100)
    amount = serializers.IntegerField(min_value = 0)

    
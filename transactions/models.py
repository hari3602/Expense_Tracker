from django.db import models
from django.utils import timezone

transaction_type = [("income", "Income"), ("expense", "Expense")]
# Create your models here.
class Transaction(models.Model):
    date = models.DateTimeField(default=timezone.now)
    txn_type = models.CharField(max_length=10, choices=transaction_type)
    category = models.CharField(max_length=100)
    amount = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.date} - {self.txn_type} - {self.category} - {self.amount}"
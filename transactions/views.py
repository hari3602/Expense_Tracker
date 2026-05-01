from django.shortcuts import render
from . import models
from django.http import JsonResponse



# Create your views here.
def transactions_data(request):
    data = []
    obj_data = models.Transaction.objects.all()
    for txn in obj_data:
        data.append({'date': txn.date, 'txn_type': txn.txn_type, 'category': txn.category, 'amount': txn.amount})
    return JsonResponse(data, safe=False)

from django.shortcuts import render
from .models import Transaction
from django.http import JsonResponse
import json
from django.utils import timezone
from django.utils.dateparse import parse_datetime   
from django.views.decorators.csrf import csrf_exempt
from . import services
 

@csrf_exempt
def transactions_data(request, id= None):
    if request.method == 'GET':
        if id is not None:
            try:
                txn, status_code = services.get_transaction_by_id(id)
                return JsonResponse({'id': txn.id, 'date': txn.date, 'txn_type': txn.txn_type, 'category': txn.category, 'amount': txn.amount},safe=False)
            except Transaction.DoesNotExist:
                return JsonResponse({'error': 'Transaction does not exist'}, status = 404 )
        else:
            data = services.get_all_transactions()
            return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        try:
            new_transaction = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid Json'}, status = 400)
        new_txn, status_code = services.create_transaction(new_transaction)
        return JsonResponse(new_txn, status = status_code)
       
    elif request.method == 'DELETE':
        response, status_code = services.delete_transaction(id)
        return JsonResponse(response, status=status_code)
           
    elif request.method == 'PATCH':
        try:
            new_patch = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid Json'}, status = 400)
        if new_patch is None:
            return JsonResponse({'error': 'No fields provided'}, status=400)
        else:
            response, status_code = services.modify_transaction(id, new_patch)
            return JsonResponse(response, status=status_code)
        
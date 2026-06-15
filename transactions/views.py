from django.shortcuts import render
from .models import Transaction
from django.http import JsonResponse
import json
from django.utils import timezone
from django.utils.dateparse import parse_datetime   
from django.views.decorators.csrf import csrf_exempt
 

@csrf_exempt
def transactions_data(request, id= None):
    if request.method == 'GET':
        if id is not None:
            try:
                txn = Transaction.objects.get(id= id)
                return JsonResponse({'id': txn.id, 'date': txn.date, 'txn_type': txn.txn_type, 'category': txn.category, 'amount': txn.amount},safe=False)
            except Transaction.DoesNotExist:
                return JsonResponse({'error': 'Transaction does not exist'}, status = 404 )
        else:
            data = []
            obj_data = Transaction.objects.all()
            for txn in obj_data:
                data.append({'id': txn.id,'date': txn.date, 'txn_type': txn.txn_type, 'category': txn.category, 'amount': txn.amount})
            return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        try:
            new_transaction = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid Json'}, status = 400)
        txn_date = new_transaction.get('date') or timezone.now()
        txn_txn_type = new_transaction.get('txn_type')
        txn_category = new_transaction.get('category')
        txn_amount = new_transaction.get('amount')

        if txn_txn_type is not None and txn_category is not None and txn_amount is not None:
            if txn_txn_type in ('income','expense') and len(txn_category) <= 100 and txn_amount >= 0:
                txn = Transaction.objects.create(
                    date = txn_date,
                    txn_type = txn_txn_type,
                    category = txn_category,
                    amount = txn_amount
                )
                return JsonResponse({'message': 'Created successfully'}, status = 201)
            else:
                return JsonResponse({'error': 'Invalid data provided'}, status = 400)
        else:
            return JsonResponse({'error': 'Missing fields'}, status = 400)

    elif request.method == 'DELETE':
        try:
            txn = Transaction.objects.get(id= id)
            txn.delete()
            return JsonResponse({'message': 'transaction deleted'}, status = 200)
        except Transaction.DoesNotExist:
            return JsonResponse({'error': 'Transaction does not exist'}, status = 404)

    elif request.method == 'PATCH':
        try:
            txn = Transaction.objects.get(id= id)
            new_patch = json.loads(request.body)
        except Transaction.DoesNotExist:
                return JsonResponse({'error': 'Transaction does not exist'}, status = 404 )
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid Json'}, status = 400)
        if new_patch is None:
            return JsonResponse({'error': 'No fields provided'}, status=400)
        
        modelfields = ("date", "txn_type", "category", "amount")
        updated_fields = []
        for key, value in new_patch.items():
            if key == 'id':
                continue
            if key not in modelfields or value is None:
                return JsonResponse({'error': 'Invalid data provided'}, status = 400)
            else:
                if key == "txn_type" and value in ('income','expense'):
                    setattr(txn, key, value)
                    updated_fields.append(key)
                elif key == "category" and isinstance(value, str) and len(value) <= 100:
                    setattr(txn, key, value)
                    updated_fields.append(key)
                elif key == "amount" and isinstance(value, int) and value >= 0:
                    setattr(txn, key, value)
                    updated_fields.append(key)
                elif key == "date":
                    parsed_date = parse_datetime(str(value))
                    if parsed_date is None:
                        return JsonResponse({'error': 'Invalid date format. Use ISO 8601 format.'}, status=400)
                    setattr(txn, key, parsed_date)
                    updated_fields.append(key)
                else:
                    return JsonResponse({'error': 'Invalid data provided'}, status = 400)
        txn.save(update_fields= updated_fields)
        return JsonResponse({'message': 'transaction modified successfully'}, status = 200)

from django.shortcuts import render
from .models import Transaction
from django.http import JsonResponse
import json
from django.utils import timezone
from django.utils.dateparse import parse_datetime   
from django.views.decorators.csrf import csrf_exempt
from .serializers import Transactions_serializer
from rest_framework.response import Response

@csrf_exempt
def transactions_data(request, id= None):
    if request.method == 'GET':
        if id is not None:
            try:
                txn = Transaction.objects.get(id= id)
                serilaized_txn = Transactions_serializer(txn)
                return Response(serilaized_txn.data)
            except Transaction.DoesNotExist:
                return Response(serilaized_txn.errors, status = 404 )
        else:
            txn = Transaction.objects.all()
            serilaized_txn = Transactions_serializer(txn, many=True)
            return Response(serilaized_txn.data)

    elif request.method == 'POST':
        new_transaction = Transactions_serializer(data = request.data)
        if new_transaction.is_valid(raise_exception=True):
                new_transaction.save()
                return Response({'message': 'Created successfully'}, status = 201)
        else:
            return Response(new_transaction.errors, status = 400)
        
    elif request.method == 'DELETE':
        try:
            txn = Transaction.objects.get(id= id)
            txn.delete()
            return Response({'message': 'transaction deleted'}, status = 200)
        except Transaction.DoesNotExist:
            return Response(txn.errors, status = 404)

    elif request.method == 'PATCH':
        try:
            txn = Transaction.objects.get(id= id)
            new_patch = json.loads(request.body)
        except Transaction.DoesNotExist:
                return Response({'error': 'Transaction does not exist'}, status = 404 )
        except json.JSONDecodeError:
            return Response({'error': 'Invalid Json'}, status = 400)
        if new_patch is None:
            return Response({'error': 'No fields provided'}, status=400)
        modify_transaction = Transactions_serializer(txn, data= new_patch, partial= True)
        if modify_transaction.is_valid():
            modify_transaction.save()
            return Response({'message': 'transaction modified successfully'}, status = 200)
        else:
            return Response(modify_transaction.errors, status = 400)
        
        
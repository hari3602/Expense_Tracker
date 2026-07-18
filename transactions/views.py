from django.shortcuts import render
from .models import Transaction
from .serializers import Transactions_serializer
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['GET', 'POST', 'PATCH', 'DELETE'])
def transactions_data(request, id= None):
    if request.method == 'GET':
        if id is not None:
            try:
                txn = Transaction.objects.get(id= id)
                serilaized_txn = Transactions_serializer(txn)
                return Response(serilaized_txn.data)
            except Transaction.DoesNotExist:
                return Response({"error": "Transaction does not exist"}, status = 404 )
        else:
            txn = Transaction.objects.all()
            serilaized_txn = Transactions_serializer(txn, many=True)
            return Response(serilaized_txn.data)

    elif request.method == 'POST':
        new_transaction = Transactions_serializer(data = request.data)
        #raise exception when validation fails
        if new_transaction.is_valid(raise_exception= True):
                new_transaction.save()
                return Response({'message': 'Created successfully'}, status = 201) 
        
    elif request.method == 'DELETE':
        try:
            txn = Transaction.objects.get(id= id)
            txn.delete()
            return Response({'message': 'transaction deleted'}, status = 200)
        except Transaction.DoesNotExist:
            return Response({"error": "Transaction does not exist"}, status = 404)

    elif request.method == 'PATCH':
        try:
            txn = Transaction.objects.get(id= id)
            new_patch = request.data
        except Transaction.DoesNotExist:
                return Response({'error': 'Transaction does not exist'}, status = 404 )
        if not new_patch:
            return Response({'error': 'No fields provided'}, status=400)
        modify_transaction = Transactions_serializer(txn, data= new_patch, partial= True)
        if modify_transaction.is_valid(raise_exception= True):
            modify_transaction.save()
            return Response({'message': 'transaction modified successfully'}, status = 200)
        
        
        
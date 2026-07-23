from django.shortcuts import render
from .models import Transaction
from .serializers import Transactions_serializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound

class TransactionAPIView(APIView):
    def get_object(self, id):
        try:
            return Transaction.objects.get(id= id)
        except Transaction.DoesNotExist:
            raise NotFound({"error": "Transaction does not exist"})
    
    def get(self, request, id= None):
        if id is not None:
            txn = self.get_object(id)
            serilaized_txn = Transactions_serializer(txn)
            return Response(serilaized_txn.data)
        else:
            txn = Transaction.objects.all()
            serilaized_txn = Transactions_serializer(txn, many=True)
            return Response(serilaized_txn.data)

    def post(self, request):
        new_transaction = Transactions_serializer(data = request.data)
        #raise exception when validation fails
        if new_transaction.is_valid(raise_exception= True):
                new_transaction.save()
                return Response({'message': 'Created successfully'}, status = 201) 
        
    def delete(self, request, id):
        txn = self.get_object(id)
        txn.delete()
        return Response({'message': 'transaction deleted'}, status = 200)
    
    def patch(self, request, id):
        txn = self.get_object(id)
        new_patch = request.data
        if not new_patch:
            return Response({'error': 'No fields provided'}, status=400)
        modify_transaction = Transactions_serializer(txn, data= new_patch, partial= True)
        if modify_transaction.is_valid(raise_exception= True):
            modify_transaction.save()
            return Response({'message': 'transaction modified successfully'}, status = 200)
        
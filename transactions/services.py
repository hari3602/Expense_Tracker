from .models import Transaction
from django.utils.dateparse import parse_datetime 
from django.utils import timezone
from .utils import is_valid_txn_type, is_valid_txn_category, is_valid_txn_amount

def get_transaction_by_id(txn_id):
    try:
        txn = Transaction.objects.get(id= txn_id)
        return txn, 200
    except Transaction.DoesNotExist:
        return {'error': 'Transaction does not exist'}, 404

def get_all_transactions():
    data = []
    txn_data = Transaction.objects.all()
    for txn in txn_data:
        data.append({'id': txn.id,'date': txn.date, 'txn_type': txn.txn_type, 'category': txn.category, 'amount': txn.amount})
    return data

def create_transaction(new_txn):
    txn_date = new_txn.get('date') or timezone.now()
    txn_txn_type = new_txn.get('txn_type')
    txn_category = new_txn.get('category')
    txn_amount = new_txn.get('amount')

    if is_valid_txn_type(txn_txn_type) and is_valid_txn_category(txn_category) and is_valid_txn_amount(txn_amount):
        Transaction.objects.create(
            date = txn_date,
            txn_type = txn_txn_type,
            category = txn_category,
            amount = txn_amount
        )
        return {'message': 'Created successfully'}, 201
    else:
        return {'error': 'Invalid data provided'}, 400

def delete_transaction(txn_id):
    txn, status_code = get_transaction_by_id(txn_id)
    if status_code == 200:
        txn.delete()
        return {'message': 'transaction deleted'}, 200
    else:
        return txn, status_code

def modify_transaction(txn_id, new_patch):
    txn, status_code = get_transaction_by_id(txn_id)
    if status_code == 200:
        pass
    else:
        return txn, status_code
    
    modelfields = ("date", "txn_type", "category", "amount")
    updated_fields = []
    for key, value in new_patch.items():
        if key == 'id':
            continue
        if key not in modelfields or value is None:
            return {'error': 'Invalid data provided'}, 400
        else:
            if key == "txn_type" and is_valid_txn_type(value):
                setattr(txn, key, value)
                updated_fields.append(key)
            elif key == "category" and is_valid_txn_category(value):
                setattr(txn, key, value)
                updated_fields.append(key)
            elif key == "amount" and is_valid_txn_amount(value):
                setattr(txn, key, value)
                updated_fields.append(key)
            elif key == "date":
                parsed_date = parse_datetime(str(value))
                if parsed_date is None:
                    return {'error': 'Invalid date format. Use ISO 8601 format.'}, 400 
                setattr(txn, key, parsed_date)
                updated_fields.append(key)
            else:
                return {'error': 'Invalid data provided'}, 400 
    txn.save(update_fields= updated_fields)
    return {'message': 'transaction modified successfully'}, 200
def is_valid_txn_type(txn_type):
    if txn_type in ("income", "expense"):
        return True
    else: 
        return False
def is_valid_txn_category(txn_category):
    if isinstance(txn_category, str) and 0 < len(txn_category) <= 100:
        return True 
    else:
        return False

def is_valid_txn_amount(txn_amount):
    if isinstance(txn_amount, int) and txn_amount >= 0:
        return True
    else:
        return False
    
def transaction_to_dict(txn):
    return{
        'id': txn.id,
        'date': txn.date,
        'txn_type': txn.txn_type,
        'category': txn.category,
        'amount': txn.amount
        }
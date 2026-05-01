from django.test import TestCase

# Create your tests here.
from models import Transaction
from django.http import JsonResponse

data = Transaction()
print(JsonResponse(data, safe=False))
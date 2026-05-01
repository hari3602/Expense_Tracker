from django.urls import path
from . import views
 
urlpatterns = [
    path("",views.transactions_data, name = "transactions data"),
    ]
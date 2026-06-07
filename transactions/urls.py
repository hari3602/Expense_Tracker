from django.urls import path
from . import views
 
urlpatterns = [
    path("",views.transactions_data, name = "transactions data"),
    path("<int:id>/", views.transactions_data, name = "transation delete"),
    ]
from django.urls import path
from . import views
 
urlpatterns = [
    path("", views.TransactionAPIView.as_view(), name="transactions data"),
    path("<int:id>/", views.TransactionAPIView.as_view(), name="transation delete"),
]
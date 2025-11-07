from django.urls import path
from . import views

urlpatterns = [
    path('pay/',views.bk, name='paymentone'),
    path('payt/',views.rk, name='paymenttwo')
   
]

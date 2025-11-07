from django.urls import path
from . import views

urlpatterns = [
    path('revie/',views.review, name='review'),
    
   
]

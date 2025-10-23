from django.urls import path
from . import views

urlpatterns = [
    path('', views.pago_list, name='pago_list'),
    path('create/', views.pago_create, name='pago_create'),
]

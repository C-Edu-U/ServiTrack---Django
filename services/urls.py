from django.urls import path
from . import views

urlpatterns = [
    path('', views.servicio_list, name='servicio_list'),
    path('create/', views.servicio_create, name='servicio_create'),
    path('<int:pk>/', views.servicio_detail, name='servicio_detail'),
    path('<int:pk>/change-status/', views.servicio_change_status, name='servicio_change_status'),
    path('<int:pk>/close/', views.servicio_close, name='servicio_close'),
]

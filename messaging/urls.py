from django.urls import path
from . import views

urlpatterns = [
    path('', views.consulta_list, name='consulta_list'),
    path('create/', views.consulta_create, name='consulta_create'),
    path('<int:pk>/respond/', views.consulta_respond, name='consulta_respond'),
]

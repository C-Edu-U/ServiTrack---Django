from django.urls import path
from . import views, reports

urlpatterns = [
    path('', views.home, name='core_home'),
    path('reportes/servicios/', reports.reportes_servicios, name='reportes_servicios'),
    path('reportes/ingresos/', reports.reportes_ingresos, name='reportes_ingresos'),
    path('reportes/tecnico-desempeno/', reports.reportes_tecnico_desempeno, name='reportes_tecnico_desempeno'),
]

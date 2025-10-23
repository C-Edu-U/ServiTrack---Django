from django.contrib import admin
from .models import ConsultaCliente

@admin.register(ConsultaCliente)
class ConsultaClienteAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "tecnico", "fecha_consulta", "fecha_respuesta")
    search_fields = ("cliente__nombre", "cliente__apellido", "tecnico__nombre", "tecnico__apellido")
    list_filter = ("fecha_consulta", "fecha_respuesta")
    readonly_fields = ("fecha_consulta", "fecha_respuesta",)

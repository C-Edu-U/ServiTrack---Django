from django.contrib import admin
from .models import Servicio

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "tecnico", "tipo_servicio", "estado", "costo", "fecha_solicitud")
    search_fields = ("cliente__nombre", "cliente__apellido", "tecnico__nombre", "tecnico__apellido")
    list_filter = ("estado", "tipo_servicio", "fecha_solicitud")
    readonly_fields = ("fecha_solicitud",)

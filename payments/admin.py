from django.contrib import admin
from .models import Pago

@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ("id", "servicio", "metodo", "monto", "estado", "fecha_pago")
    search_fields = ("servicio__cliente__nombre", "servicio__cliente__apellido")
    list_filter = ("estado", "metodo", "fecha_pago")
    readonly_fields = ("fecha_pago",)

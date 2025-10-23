from django.contrib import admin
from .models import Equipo

@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ("tipo_equipo", "marca", "modelo", "cliente", "fecha_ingreso")
    search_fields = ("tipo_equipo", "marca", "modelo", "numero_serie", "cliente__nombre", "cliente__apellido")
    list_filter = ("tipo_equipo", "fecha_ingreso")
    readonly_fields = ("fecha_ingreso",)

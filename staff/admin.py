from django.contrib import admin
from .models import Tecnico

@admin.register(Tecnico)
class TecnicoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "especialidad", "email", "activo", "fecha_registro")
    search_fields = ("nombre", "apellido", "email", "especialidad")
    list_filter = ("activo", "fecha_registro")
    readonly_fields = ("fecha_registro",)

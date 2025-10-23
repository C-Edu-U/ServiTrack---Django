from django.contrib import admin
from .models import TipoCliente, TipoServicio, MetodoPago

@admin.register(TipoCliente)
class TipoClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion", "created_at")
    search_fields = ("nombre", "descripcion")
    list_filter = ("created_at",)

@admin.register(TipoServicio)
class TipoServicioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion", "created_at")
    search_fields = ("nombre", "descripcion")
    list_filter = ("created_at",)

@admin.register(MetodoPago)
class MetodoPagoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion", "created_at")
    search_fields = ("nombre", "descripcion")
    list_filter = ("created_at",)

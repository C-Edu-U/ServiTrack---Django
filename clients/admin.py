from django.contrib import admin
from .models import Cliente

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "email", "tipo", "fecha_registro")
    search_fields = ("nombre", "apellido", "email")
    list_filter = ("tipo", "fecha_registro")
    readonly_fields = ("fecha_registro",)

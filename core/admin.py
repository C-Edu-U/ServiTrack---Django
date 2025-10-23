from django.contrib import admin
from .models import ActionLog


@admin.register(ActionLog)
class ActionLogAdmin(admin.ModelAdmin):
    list_display = ("id", "action", "table", "record_id", "user", "created_at")
    search_fields = ("table", "record_id", "user__username")
    list_filter = ("action", "table", "created_at")

# Register your models here.

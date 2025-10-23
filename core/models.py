from django.db import models
from django.contrib.auth.models import User

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class ActionLog(TimeStampedModel):
    ACTIONS = [
        ("CREATE", "Create"),
        ("UPDATE", "Update"),
        ("DELETE", "Delete"),
        ("STATE",  "State change"),
        ("LOGIN",  "Login"),
    ]
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=10, choices=ACTIONS)
    table = models.CharField(max_length=100)
    record_id = models.CharField(max_length=50)
    before = models.JSONField(null=True, blank=True)
    after = models.JSONField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.action} {self.table}#{self.record_id}"


def log_action(*, user, table: str, record_id: str, action: str, before=None, after=None, notes=""):
    ActionLog.objects.create(
        user=user if getattr(user, "is_authenticated", False) else None,
        table=table,
        record_id=str(record_id),
        action=action,
        before=before,
        after=after,
        notes=notes,
    )

# Create your models here.

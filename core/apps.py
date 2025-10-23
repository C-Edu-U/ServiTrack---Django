from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        # Place to import signals later (e.g., services status changes)
        try:
            import core.signals  # noqa: F401
        except Exception:
            pass
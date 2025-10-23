from django.db import models
from core.models import TimeStampedModel
from catalog.models import TipoCliente

class Cliente(TimeStampedModel):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    direccion = models.CharField(max_length=255, blank=True)
    tipo = models.ForeignKey(TipoCliente, on_delete=models.PROTECT, default=None)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=["email"])]

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# Create your models here.

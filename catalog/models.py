from django.db import models
from core.models import TimeStampedModel

class TipoCliente(TimeStampedModel):
    nombre = models.CharField(max_length=100, unique=True)  # Consulta / Activo
    descripcion = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.nombre

class TipoServicio(TimeStampedModel):
    nombre = models.CharField(max_length=100, unique=True)  # Mantenimiento / Reparación / Instalación
    descripcion = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.nombre

class MetodoPago(TimeStampedModel):
    nombre = models.CharField(max_length=100, unique=True)  # Efectivo / Transferencia / Tarjeta
    descripcion = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.nombre

# Create your models here.

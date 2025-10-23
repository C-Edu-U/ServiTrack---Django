from django.db import models
from core.models import TimeStampedModel
from clients.models import Cliente

class Equipo(TimeStampedModel):
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name="equipos")
    tipo_equipo = models.CharField(max_length=100)
    marca = models.CharField(max_length=100, blank=True)
    modelo = models.CharField(max_length=100, blank=True)
    numero_serie = models.CharField(max_length=100, blank=True)
    descripcion_problema = models.TextField(blank=True)
    fecha_ingreso = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo_equipo} - {self.marca} {self.modelo}"

# Create your models here.

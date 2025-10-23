from django.db import models
from core.models import TimeStampedModel
from clients.models import Cliente
from staff.models import Tecnico

class ConsultaCliente(TimeStampedModel):
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name="consultas")
    tecnico = models.ForeignKey(Tecnico, null=True, blank=True, on_delete=models.SET_NULL, related_name="consultas")
    mensaje = models.TextField()
    fecha_consulta = models.DateTimeField(auto_now_add=True)
    respuesta = models.TextField(blank=True)
    fecha_respuesta = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Consulta #{self.id} - {self.cliente}"

# Create your models here.

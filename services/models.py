from django.db import models
from core.models import TimeStampedModel
from clients.models import Cliente
from staff.models import Tecnico
from assets.models import Equipo
from catalog.models import TipoServicio

class Servicio(TimeStampedModel):
    ESTADOS = [
        ("PENDIENTE", "Pendiente"),
        ("ASIGNADO", "Asignado"),
        ("EN_PROCESO", "En Proceso"),
        ("FINALIZADO", "Finalizado/Pend. de pago"),
        ("PAGADO", "Pagado"),
        ("CERRADO", "Cerrado"),
    ]
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name="servicios")
    tecnico = models.ForeignKey(Tecnico, on_delete=models.PROTECT, related_name="servicios")
    equipo = models.ForeignKey(Equipo, on_delete=models.PROTECT, related_name="servicios")
    tipo_servicio = models.ForeignKey(TipoServicio, on_delete=models.PROTECT)
    fecha_solicitud = models.DateTimeField(auto_now_add=True)
    fecha_entrega = models.DateTimeField(null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="PENDIENTE")
    costo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    descripcion_trabajo = models.TextField(blank=True)

    class Meta:
        indexes = [models.Index(fields=["estado", "fecha_solicitud"])]

    def __str__(self):
        return f"Servicio #{self.id} - {self.cliente} - {self.estado}"

# Create your models here.

from django.db import models
from core.models import TimeStampedModel
from services.models import Servicio
from catalog.models import MetodoPago

class Pago(TimeStampedModel):
    ESTADO = [
        ("COMPLETADO", "Completado"),
        ("PENDIENTE", "Pendiente"),
        ("CANCELADO", "Cancelado"),
    ]
    servicio = models.ForeignKey(Servicio, on_delete=models.PROTECT, related_name="pagos")
    metodo = models.ForeignKey(MetodoPago, on_delete=models.PROTECT)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_pago = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=15, choices=ESTADO, default="COMPLETADO")

    def __str__(self):
        return f"Pago #{self.id} - {self.servicio} - ${self.monto}"

# Create your models here.

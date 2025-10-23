from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from services.models import Servicio

@receiver(post_save, sender=Servicio)
def servicio_status_changed(sender, instance, created, **kwargs):
    """Send notification when service status changes"""
    if not created:  # Only for updates, not new services
        # Print to console (as requested)
        print(f"NOTIFICACIÓN: Servicio #{instance.id} cambió de estado a {instance.estado}")
        print(f"Cliente: {instance.cliente}")
        print(f"Técnico: {instance.tecnico}")
        print(f"Equipo: {instance.equipo}")
        print("-" * 50)
        
        # Optional: Send email notification
        # Uncomment the following lines if you want email notifications
        # try:
        #     send_mail(
        #         subject=f'Servicio #{instance.id} - Estado: {instance.estado}',
        #         message=f'El servicio #{instance.id} ha cambiado de estado a {instance.estado}.\n\nCliente: {instance.cliente}\nTécnico: {instance.tecnico}',
        #         from_email=settings.DEFAULT_FROM_EMAIL,
        #         recipient_list=[instance.cliente.email, instance.tecnico.email],
        #         fail_silently=True,
        #     )
        # except Exception as e:
        #     print(f"Error sending email: {e}")

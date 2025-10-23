from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Pago
from services.models import Servicio
from catalog.models import MetodoPago
from core.models import log_action

@login_required
def pago_list(request):
    """List payments"""
    pagos = Pago.objects.all().order_by('-fecha_pago')
    paginator = Paginator(pagos, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'payments/pago_list.html', {'page_obj': page_obj})

@login_required
def pago_create(request):
    """Create new payment"""
    if request.method == 'POST':
        servicio_id = request.POST.get('servicio')
        metodo_id = request.POST.get('metodo')
        monto = request.POST.get('monto')
        
        try:
            servicio = Servicio.objects.get(id=servicio_id)
            metodo = MetodoPago.objects.get(id=metodo_id)
            
            pago = Pago.objects.create(
                servicio=servicio,
                metodo=metodo,
                monto=float(monto)
            )
            
            # Update service status to PAGADO if payment is completed
            if pago.estado == 'COMPLETADO':
                old_status = servicio.estado
                servicio.estado = 'PAGADO'
                servicio.save()
                
                log_action(
                    user=request.user,
                    table='Servicio',
                    record_id=str(servicio.id),
                    action='STATE',
                    before={'estado': old_status},
                    after={'estado': 'PAGADO'}
                )
            
            log_action(
                user=request.user,
                table='Pago',
                record_id=str(pago.id),
                action='CREATE',
                after={'servicio': str(servicio), 'monto': str(monto)}
            )
            
            messages.success(request, f'Pago registrado exitosamente')
            return redirect('pago_list')
        except Exception as e:
            messages.error(request, f'Error al registrar pago: {str(e)}')
    
    servicios = Servicio.objects.filter(estado__in=['FINALIZADO', 'PAGADO'])
    metodos = MetodoPago.objects.all()
    return render(request, 'payments/pago_form.html', {
        'servicios': servicios,
        'metodos': metodos,
    })

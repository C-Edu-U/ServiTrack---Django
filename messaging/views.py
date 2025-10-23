from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.utils import timezone
from .models import ConsultaCliente
from clients.models import Cliente
from staff.models import Tecnico
from core.models import log_action

@login_required
def consulta_list(request):
    """List consultations"""
    consultas = ConsultaCliente.objects.all().order_by('-fecha_consulta')
    paginator = Paginator(consultas, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'messaging/consulta_list.html', {'page_obj': page_obj})

@login_required
def consulta_create(request):
    """Create new consultation"""
    if request.method == 'POST':
        cliente_id = request.POST.get('cliente')
        tecnico_id = request.POST.get('tecnico')
        mensaje = request.POST.get('mensaje')
        
        try:
            cliente = Cliente.objects.get(id=cliente_id)
            tecnico = Tecnico.objects.get(id=tecnico_id) if tecnico_id else None
            
            consulta = ConsultaCliente.objects.create(
                cliente=cliente,
                tecnico=tecnico,
                mensaje=mensaje
            )
            
            log_action(
                user=request.user,
                table='ConsultaCliente',
                record_id=str(consulta.id),
                action='CREATE',
                after={'cliente': str(cliente), 'mensaje': mensaje[:50]}
            )
            
            messages.success(request, 'Consulta creada exitosamente')
            return redirect('consulta_list')
        except Exception as e:
            messages.error(request, f'Error al crear consulta: {str(e)}')
    
    clientes = Cliente.objects.all()
    tecnicos = Tecnico.objects.filter(activo=True)
    return render(request, 'messaging/consulta_form.html', {
        'clientes': clientes,
        'tecnicos': tecnicos,
    })

@login_required
def consulta_respond(request, pk):
    """Respond to consultation"""
    consulta = get_object_or_404(ConsultaCliente, pk=pk)
    if request.method == 'POST':
        respuesta = request.POST.get('respuesta')
        consulta.respuesta = respuesta
        consulta.fecha_respuesta = timezone.now()
        consulta.save()
        
        log_action(
            user=request.user,
            table='ConsultaCliente',
            record_id=str(consulta.id),
            action='UPDATE',
            after={'respuesta': respuesta[:50]}
        )
        
        messages.success(request, 'Respuesta enviada exitosamente')
        return redirect('consulta_list')
    
    return render(request, 'messaging/consulta_respond.html', {'consulta': consulta})

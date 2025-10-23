from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Servicio
from clients.models import Cliente
from staff.models import Tecnico
from assets.models import Equipo
from catalog.models import TipoServicio
from core.models import log_action

@login_required
def servicio_list(request):
    """List services with filters"""
    servicios = Servicio.objects.all().order_by('-fecha_solicitud')
    
    # Filter by status
    estado = request.GET.get('estado')
    if estado:
        servicios = servicios.filter(estado=estado)
    
    # Filter by technician
    tecnico_id = request.GET.get('tecnico')
    if tecnico_id:
        servicios = servicios.filter(tecnico_id=tecnico_id)
    
    paginator = Paginator(servicios, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    tecnicos = Tecnico.objects.filter(activo=True)
    estados = [choice[0] for choice in Servicio.ESTADOS]
    
    return render(request, 'services/servicio_list.html', {
        'page_obj': page_obj,
        'tecnicos': tecnicos,
        'estados': estados,
        'current_estado': estado,
        'current_tecnico': tecnico_id,
    })

@login_required
def servicio_detail(request, pk):
    """Service detail view"""
    servicio = get_object_or_404(Servicio, pk=pk)
    return render(request, 'services/servicio_detail.html', {'servicio': servicio})

@login_required
def servicio_create(request):
    """Create new service"""
    if request.method == 'POST':
        cliente_id = request.POST.get('cliente')
        tecnico_id = request.POST.get('tecnico')
        equipo_id = request.POST.get('equipo')
        tipo_servicio_id = request.POST.get('tipo_servicio')
        descripcion = request.POST.get('descripcion_trabajo', '')
        costo = request.POST.get('costo')
        
        try:
            cliente = Cliente.objects.get(id=cliente_id)
            # Validate client is active
            if cliente.tipo.nombre != 'Activo':
                messages.error(request, 'Solo clientes activos pueden solicitar servicios')
                return redirect('servicio_create')
            
            tecnico = Tecnico.objects.get(id=tecnico_id)
            equipo = Equipo.objects.get(id=equipo_id)
            tipo_servicio = TipoServicio.objects.get(id=tipo_servicio_id)
            
            servicio = Servicio.objects.create(
                cliente=cliente,
                tecnico=tecnico,
                equipo=equipo,
                tipo_servicio=tipo_servicio,
                descripcion_trabajo=descripcion,
                costo=float(costo) if costo else None
            )
            
            log_action(
                user=request.user,
                table='Servicio',
                record_id=str(servicio.id),
                action='CREATE',
                after={'cliente': str(cliente), 'estado': 'PENDIENTE'}
            )
            
            messages.success(request, f'Servicio #{servicio.id} creado exitosamente')
            return redirect('servicio_detail', pk=servicio.id)
        except Exception as e:
            messages.error(request, f'Error al crear servicio: {str(e)}')
    
    clientes_activos = Cliente.objects.filter(tipo__nombre='Activo')
    tecnicos = Tecnico.objects.filter(activo=True)
    equipos = Equipo.objects.all()
    tipos_servicio = TipoServicio.objects.all()
    
    return render(request, 'services/servicio_form.html', {
        'clientes': clientes_activos,
        'tecnicos': tecnicos,
        'equipos': equipos,
        'tipos_servicio': tipos_servicio,
    })

@login_required
def servicio_change_status(request, pk):
    """Change service status"""
    servicio = get_object_or_404(Servicio, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('estado')
        if new_status in [choice[0] for choice in Servicio.ESTADOS]:
            old_status = servicio.estado
            servicio.estado = new_status
            
            # Set delivery date if finalizing
            if new_status == 'FINALIZADO' and not servicio.fecha_entrega:
                from django.utils import timezone
                servicio.fecha_entrega = timezone.now()
            
            servicio.save()
            
            log_action(
                user=request.user,
                table='Servicio',
                record_id=str(servicio.id),
                action='STATE',
                before={'estado': old_status},
                after={'estado': new_status}
            )
            
            messages.success(request, f'Estado del servicio cambiado a {new_status}')
        else:
            messages.error(request, 'Estado inválido')
    
    return redirect('servicio_detail', pk=servicio.id)

@login_required
def servicio_close(request, pk):
    """Close service (set to CERRADO)"""
    servicio = get_object_or_404(Servicio, pk=pk)
    if request.method == 'POST':
        old_status = servicio.estado
        servicio.estado = 'CERRADO'
        servicio.save()
        
        log_action(
            user=request.user,
            table='Servicio',
            record_id=str(servicio.id),
            action='STATE',
            before={'estado': old_status},
            after={'estado': 'CERRADO'}
        )
        
        messages.success(request, 'Servicio cerrado exitosamente')
    
    return redirect('servicio_detail', pk=servicio.id)

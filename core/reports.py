from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg, Sum
from django.utils import timezone
from datetime import datetime, timedelta
from services.models import Servicio
from payments.models import Pago
from staff.models import Tecnico

@login_required
def reportes_servicios(request):
    """Report: Services by status/date/technician"""
    servicios = Servicio.objects.all()
    
    # Filter by date range
    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio:
        servicios = servicios.filter(fecha_solicitud__date__gte=fecha_inicio)
    if fecha_fin:
        servicios = servicios.filter(fecha_solicitud__date__lte=fecha_fin)
    
    # Filter by technician
    tecnico_id = request.GET.get('tecnico')
    if tecnico_id:
        servicios = servicios.filter(tecnico_id=tecnico_id)
    
    # Filter by status
    estado = request.GET.get('estado')
    if estado:
        servicios = servicios.filter(estado=estado)
    
    # Statistics
    total_servicios = servicios.count()
    servicios_por_estado = servicios.values('estado').annotate(count=Count('id')).order_by('estado')
    servicios_por_tecnico = servicios.values('tecnico__nombre', 'tecnico__apellido').annotate(count=Count('id')).order_by('-count')
    
    tecnicos = Tecnico.objects.filter(activo=True)
    estados = [choice[0] for choice in Servicio.ESTADOS]
    
    context = {
        'servicios': servicios.order_by('-fecha_solicitud')[:50],  # Last 50 services
        'total_servicios': total_servicios,
        'servicios_por_estado': servicios_por_estado,
        'servicios_por_tecnico': servicios_por_tecnico,
        'tecnicos': tecnicos,
        'estados': estados,
        'fecha_inicio': fecha_inicio,
        'fecha_fin': fecha_fin,
        'tecnico_id': tecnico_id,
        'estado': estado,
    }
    
    return render(request, 'reports/servicios.html', context)

@login_required
def reportes_ingresos(request):
    """Report: Income by date/payment method"""
    pagos = Pago.objects.filter(estado='COMPLETADO')
    
    # Filter by date range
    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    if fecha_inicio:
        pagos = pagos.filter(fecha_pago__date__gte=fecha_inicio)
    if fecha_fin:
        pagos = pagos.filter(fecha_pago__date__lte=fecha_fin)
    
    # Filter by payment method
    metodo_id = request.GET.get('metodo')
    if metodo_id:
        pagos = pagos.filter(metodo_id=metodo_id)
    
    # Statistics
    total_ingresos = pagos.aggregate(total=Sum('monto'))['total'] or 0
    ingresos_por_metodo = pagos.values('metodo__nombre').annotate(
        total=Sum('monto'), 
        count=Count('id')
    ).order_by('-total')
    
    # Daily income for the last 30 days
    fecha_limite = timezone.now().date() - timedelta(days=30)
    ingresos_diarios = pagos.filter(fecha_pago__date__gte=fecha_limite).extra(
        select={'fecha': 'date(fecha_pago)'}
    ).values('fecha').annotate(
        total=Sum('monto'),
        count=Count('id')
    ).order_by('fecha')
    
    from catalog.models import MetodoPago
    metodos = MetodoPago.objects.all()
    
    context = {
        'pagos': pagos.order_by('-fecha_pago')[:50],  # Last 50 payments
        'total_ingresos': total_ingresos,
        'ingresos_por_metodo': ingresos_por_metodo,
        'ingresos_diarios': ingresos_diarios,
        'metodos': metodos,
        'fecha_inicio': fecha_inicio,
        'fecha_fin': fecha_fin,
        'metodo_id': metodo_id,
    }
    
    return render(request, 'reports/ingresos.html', context)

@login_required
def reportes_tecnico_desempeno(request):
    """Report: Technician performance"""
    tecnicos = Tecnico.objects.filter(activo=True)
    
    # Filter by technician
    tecnico_id = request.GET.get('tecnico')
    if tecnico_id:
        tecnicos = tecnicos.filter(id=tecnico_id)
    
    # Filter by date range
    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')
    
    desempeno_data = []
    
    for tecnico in tecnicos:
        servicios_tecnico = Servicio.objects.filter(tecnico=tecnico)
        
        if fecha_inicio:
            servicios_tecnico = servicios_tecnico.filter(fecha_solicitud__date__gte=fecha_inicio)
        if fecha_fin:
            servicios_tecnico = servicios_tecnico.filter(fecha_solicitud__date__lte=fecha_fin)
        
        # Calculate statistics
        total_servicios = servicios_tecnico.count()
        servicios_por_estado = servicios_tecnico.values('estado').annotate(count=Count('id'))
        
        # Calculate average days from PENDIENTE to PAGADO
        servicios_completados = servicios_tecnico.filter(estado='PAGADO')
        dias_promedio = 0
        if servicios_completados.exists():
            total_dias = 0
            for servicio in servicios_completados:
                if servicio.fecha_entrega:
                    dias = (servicio.fecha_entrega - servicio.fecha_solicitud).days
                    total_dias += dias
            dias_promedio = total_dias / servicios_completados.count()
        
        desempeno_data.append({
            'tecnico': tecnico,
            'total_servicios': total_servicios,
            'servicios_por_estado': dict(servicios_por_estado),
            'dias_promedio': round(dias_promedio, 1),
            'servicios_completados': servicios_completados.count(),
        })
    
    # Sort by total services
    desempeno_data.sort(key=lambda x: x['total_servicios'], reverse=True)
    
    context = {
        'desempeno_data': desempeno_data,
        'tecnicos': Tecnico.objects.filter(activo=True),
        'fecha_inicio': fecha_inicio,
        'fecha_fin': fecha_fin,
        'tecnico_id': tecnico_id,
    }
    
    return render(request, 'reports/tecnico_desempeno.html', context)

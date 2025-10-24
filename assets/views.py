from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Equipo
from clients.models import Cliente

@login_required
def equipo_list(request):
    """Lista todos los equipos"""
    equipos = Equipo.objects.all().order_by('-fecha_ingreso')
    return render(request, 'assets/equipo_list.html', {'equipos': equipos})

@login_required
def equipo_create(request):
    """Crear nuevo equipo"""
    if request.method == 'POST':
        try:
            cliente_id = request.POST.get('cliente')
            cliente = get_object_or_404(Cliente, id=cliente_id)
            
            equipo = Equipo.objects.create(
                cliente=cliente,
                tipo_equipo=request.POST.get('tipo_equipo'),
                marca=request.POST.get('marca', ''),
                modelo=request.POST.get('modelo', ''),
                numero_serie=request.POST.get('numero_serie', ''),
                descripcion_problema=request.POST.get('descripcion_problema', '')
            )
            messages.success(request, f'Equipo {equipo.tipo_equipo} agregado exitosamente.')
            return redirect('assets:equipo_list')
        except Exception as e:
            messages.error(request, f'Error al crear el equipo: {str(e)}')
    
    clientes = Cliente.objects.all().order_by('nombre')
    return render(request, 'assets/equipo_form.html', {'clientes': clientes})

@login_required
def equipo_detail(request, pk):
    """Detalle de un equipo"""
    equipo = get_object_or_404(Equipo, pk=pk)
    return render(request, 'assets/equipo_detail.html', {'equipo': equipo})

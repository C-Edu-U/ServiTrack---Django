from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Cliente
from catalog.models import TipoCliente
from core.models import log_action

@login_required
def cliente_list(request):
    """List all clients"""
    clientes = Cliente.objects.all().order_by('-fecha_registro')
    paginator = Paginator(clientes, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'clients/cliente_list.html', {'page_obj': page_obj})

@login_required
def cliente_detail(request, pk):
    """Client detail view"""
    cliente = get_object_or_404(Cliente, pk=pk)
    return render(request, 'clients/cliente_detail.html', {'cliente': cliente})

@login_required
def cliente_create(request):
    """Create new client"""
    if request.method == 'POST':
        # Handle form submission
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono', '')
        direccion = request.POST.get('direccion', '')
        tipo_id = request.POST.get('tipo')
        
        try:
            tipo = TipoCliente.objects.get(id=tipo_id)
            cliente = Cliente.objects.create(
                nombre=nombre,
                apellido=apellido,
                email=email,
                telefono=telefono,
                direccion=direccion,
                tipo=tipo
            )
            log_action(
                user=request.user,
                table='Cliente',
                record_id=str(cliente.id),
                action='CREATE',
                after={'nombre': nombre, 'apellido': apellido, 'email': email}
            )
            messages.success(request, f'Cliente {cliente} creado exitosamente')
            return redirect('cliente_detail', pk=cliente.id)
        except Exception as e:
            messages.error(request, f'Error al crear cliente: {str(e)}')
    
    tipos = TipoCliente.objects.all()
    return render(request, 'clients/cliente_form.html', {'tipos': tipos})

@login_required
def cliente_update(request, pk):
    """Update client"""
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        before_data = {'nombre': cliente.nombre, 'apellido': cliente.apellido, 'email': cliente.email}
        cliente.nombre = request.POST.get('nombre')
        cliente.apellido = request.POST.get('apellido')
        cliente.email = request.POST.get('email')
        cliente.telefono = request.POST.get('telefono', '')
        cliente.direccion = request.POST.get('direccion', '')
        tipo_id = request.POST.get('tipo')
        cliente.tipo = TipoCliente.objects.get(id=tipo_id)
        cliente.save()
        
        log_action(
            user=request.user,
            table='Cliente',
            record_id=str(cliente.id),
            action='UPDATE',
            before=before_data,
            after={'nombre': cliente.nombre, 'apellido': cliente.apellido, 'email': cliente.email}
        )
        messages.success(request, f'Cliente {cliente} actualizado exitosamente')
        return redirect('cliente_detail', pk=cliente.id)
    
    tipos = TipoCliente.objects.all()
    return render(request, 'clients/cliente_form.html', {'cliente': cliente, 'tipos': tipos})

@login_required
def cliente_delete(request, pk):
    """Delete client"""
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        log_action(
            user=request.user,
            table='Cliente',
            record_id=str(cliente.id),
            action='DELETE',
            before={'nombre': cliente.nombre, 'apellido': cliente.apellido, 'email': cliente.email}
        )
        cliente.delete()
        messages.success(request, 'Cliente eliminado exitosamente')
        return redirect('cliente_list')
    return render(request, 'clients/cliente_confirm_delete.html', {'cliente': cliente})

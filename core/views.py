from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.contrib import messages
from .models import ActionLog

@login_required
def home(request):
    """Home view with role-based content"""
    user = request.user
    context = {
        'user': user,
        'is_admin': user.groups.filter(name='Admin').exists(),
        'is_tecnico': user.groups.filter(name='Tecnico').exists(),
        'is_cliente': user.groups.filter(name='Cliente').exists(),
    }
    return render(request, 'core/home.html', context)

def log_action_decorator(func):
    """Decorator to log actions"""
    def wrapper(request, *args, **kwargs):
        result = func(request, *args, **kwargs)
        # Log the action
        ActionLog.objects.create(
            user=request.user if request.user.is_authenticated else None,
            action='LOGIN' if 'login' in func.__name__ else 'UPDATE',
            table=func.__name__,
            record_id=str(request.user.id) if request.user.is_authenticated else 'anonymous',
        )
        return result
    return wrapper

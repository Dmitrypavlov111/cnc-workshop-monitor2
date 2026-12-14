from django.shortcuts import render, get_object_or_404
from .models import Machine


def dashboard(request):
    """Главная страница — схема цеха со станками."""
    machines = Machine.objects.all().order_by('number')
    context = {
        'machines': machines,
    }
    return render(request, 'machines/dashboard.html', context)


def machine_detail(request, pk):
    """Страница просмотра информации о станке (для мастера)."""
    machine = get_object_or_404(Machine, pk=pk)
    context = {
        'machine': machine,
    }
    return render(request, 'machines/machine_detail.html', context)

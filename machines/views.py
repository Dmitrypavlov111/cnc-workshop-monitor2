from django.shortcuts import render, get_object_or_404
from .models import Machine, Material, FinishedGood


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


def warehouse_list(request):
    """Склад сырья — список всех материалов."""
    materials = Material.objects.all().order_by('name')
    context = {
        'materials': materials,
    }
    return render(request, 'machines/warehouse.html', context)


def finished_list(request):
    """Склад готовой продукции — список всех ГП."""
    finished_goods = FinishedGood.objects.select_related('part').all().order_by('part__name')
    context = {
        'finished_goods': finished_goods,
    }
    return render(request, 'machines/finished.html', context)

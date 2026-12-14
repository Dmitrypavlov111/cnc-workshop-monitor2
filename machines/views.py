from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Machine, Material, FinishedGood, Part
from .forms import MaterialForm, PartForm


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
    """Склад сырья — список всех материалов с поиском."""
    search_query = request.GET.get('search', '').strip()
    materials = Material.objects.all().order_by('name')
    
    # Фильтрация по поисковому запросу
    if search_query:
        materials = materials.filter(
            Q(name__icontains=search_query) | 
            Q(article__icontains=search_query)
        )
    
    context = {
        'materials': materials,
        'search_query': search_query,
    }
    return render(request, 'machines/warehouse.html', context)


def finished_list(request):
    """Склад готовой продукции — список всех ГП с поиском."""
    search_query = request.GET.get('search', '').strip()
    finished_goods = FinishedGood.objects.select_related('part').all().order_by('part__name')
    
    # Фильтрация по поисковому запросу
    if search_query:
        finished_goods = finished_goods.filter(
            Q(part__name__icontains=search_query) | 
            Q(part__article__icontains=search_query)
        )
    
    context = {
        'finished_goods': finished_goods,
        'search_query': search_query,
    }
    return render(request, 'machines/finished.html', context)


def add_material(request):
    """Добавление нового материала."""
    if request.method == 'POST':
        form = MaterialForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('warehouse_list')
    else:
        form = MaterialForm()
    
    context = {
        'form': form,
        'title': 'Добавить материал',
        'cancel_url': 'warehouse_list',
    }
    return render(request, 'machines/form.html', context)


def add_part(request):
    """Добавление новой детали."""
    if request.method == 'POST':
        form = PartForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('finished_list')
    else:
        form = PartForm()
    
    context = {
        'form': form,
        'title': 'Добавить деталь',
        'cancel_url': 'finished_list',
    }
    return render(request, 'machines/form.html', context)


def edit_material(request, pk):
    """Редактирование материала."""
    material = get_object_or_404(Material, pk=pk)
    
    if request.method == 'POST':
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            return redirect('warehouse_list')
    else:
        form = MaterialForm(instance=material)
    
    context = {
        'form': form,
        'material': material,
    }
    return render(request, 'machines/edit_material.html', context)

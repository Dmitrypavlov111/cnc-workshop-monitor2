from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Machine, Material, FinishedGood, Part, InventoryLog
from .forms import MaterialForm, PartForm

def dashboard(request):
    return render(request, 'machines/dashboard.html', {'machines': Machine.objects.all().order_by('number')})

def machine_detail(request, pk):
    return render(request, 'machines/machine_detail.html', {'machine': get_object_or_404(Machine, pk=pk)})

def warehouse_list(request):
    query = request.GET.get('search')
    materials = Material.objects.filter(Q(name__icontains=query) | Q(article__icontains=query)) if query else Material.objects.all()
    return render(request, 'machines/warehouse.html', {'materials': materials})

def finished_list(request):
    query = request.GET.get('search')
    finished = FinishedGood.objects.filter(Q(part__name__icontains=query) | Q(part__article__icontains=query)) if query else FinishedGood.objects.all()
    return render(request, 'machines/finished.html', {'finished_goods': finished})

def add_material(request):
    form = MaterialForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('warehouse_list')
    return render(request, 'machines/form.html', {'form': form, 'title': 'Добавить материал'})

def add_part(request):
    form = PartForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('finished_list')
    return render(request, 'machines/form.html', {'form': form, 'title': 'Добавить деталь'})

def edit_material(request, pk):
    material = get_object_or_404(Material, pk=pk)
    if request.method == 'POST':
        old_stock = material.current_stock
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            saved_material = form.save()
            new_stock = saved_material.current_stock
            if old_stock != new_stock:
                InventoryLog.objects.create(
                    material=saved_material,
                    user=request.user if request.user.is_authenticated else None,
                    change_amount=new_stock - old_stock,
                    old_value=old_stock,
                    new_value=new_stock,
                    comment="Ручная корректировка остатка"
                )
            return redirect('warehouse_list')
    else:
        form = MaterialForm(instance=material)
    return render(request, 'machines/form.html', {'form': form, 'title': f'Редактировать: {material.name}'})

def inventory_history(request):
    logs = InventoryLog.objects.all().order_by('-created_at')
    return render(request, 'machines/history.html', {'logs': logs})

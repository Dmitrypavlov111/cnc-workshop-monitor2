from django.shortcuts import render
from .models import Machine


def dashboard(request):
    """Главная страница — схема цеха со станками."""
    machines = Machine.objects.all().order_by('number')
    context = {
        'machines': machines,
    }
    return render(request, 'machines/dashboard.html', context)

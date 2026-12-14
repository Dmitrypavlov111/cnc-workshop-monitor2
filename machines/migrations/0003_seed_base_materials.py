from django.db import migrations


def create_base_materials(apps, schema_editor):
    """Создаёт 8 базовых материалов для склада."""
    Material = apps.get_model('machines', 'Material')
    
    materials_data = [
        {
            'name': 'Сталь 45 (круг)',
            'article': 'ST45-KRUG',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 500.00,
            'min_stock': 50.00,
        },
        {
            'name': 'Сталь 40Х (круг)',
            'article': 'ST40H-KRUG',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 500.00,
            'min_stock': 50.00,
        },
        {
            'name': '12Х18Н10Т (нержавейка)',
            'article': '12X18H10T',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 100.00,
            'min_stock': 50.00,
        },
        {
            'name': 'Латунь ЛС59-1',
            'article': 'LS59-1',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 50.00,
            'min_stock': 50.00,
        },
        {
            'name': 'Сталь 20 (лист)',
            'article': 'ST20-LIST',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 1000.00,
            'min_stock': 50.00,
        },
        {
            'name': 'Ст3 (лист)',
            'article': 'ST3-LIST',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 1000.00,
            'min_stock': 50.00,
        },
        {
            'name': '09Г2С (лист)',
            'article': '09G2S-LIST',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 500.00,
            'min_stock': 50.00,
        },
        {
            'name': 'Алюминий Д16Т (плита)',
            'article': 'D16T-PLITA',
            'category': 'METAL',
            'unit': 'кг',
            'current_stock': 200.00,
            'min_stock': 50.00,
        },
    ]
    
    for material_data in materials_data:
        Material.objects.create(**material_data)


def remove_base_materials(apps, schema_editor):
    """Удаляет базовые материалы (для отката миграции)."""
    Material = apps.get_model('machines', 'Material')
    articles = [
        'ST45-KRUG', 'ST40H-KRUG', '12X18H10T', 'LS59-1',
        'ST20-LIST', 'ST3-LIST', '09G2S-LIST', 'D16T-PLITA',
    ]
    Material.objects.filter(article__in=articles).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('machines', '0002_add_warehouse_models'),
    ]

    operations = [
        migrations.RunPython(create_base_materials, remove_base_materials),
    ]

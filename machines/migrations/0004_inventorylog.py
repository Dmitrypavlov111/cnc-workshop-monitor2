from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('machines', '0003_seed_base_materials'),
    ]

    operations = [
        migrations.CreateModel(
            name='InventoryLog',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('material', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='machines.material', verbose_name='Материал')),
                ('user', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to='auth.user', verbose_name='Пользователь')),
                ('change_amount', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Изменение')),
                ('old_value', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Было')),
                ('new_value', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Стало')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Дата')),
                ('comment', models.CharField(blank=True, max_length=255, verbose_name='Комментарий')),
            ],
            options={
                'verbose_name': 'История склада',
                'verbose_name_plural': 'История склада',
                'ordering': ['-created_at'],
            },
        ),
    ]

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('machines', '0001_initial'),
    ]

    operations = [
        # Расширение модели Machine
        migrations.AddField(
            model_name='machine',
            name='model_name',
            field=models.CharField(blank=True, max_length=100, verbose_name='Модель'),
        ),
        migrations.AddField(
            model_name='machine',
            name='serial_number',
            field=models.CharField(blank=True, max_length=100, verbose_name='Серийный номер'),
        ),
        migrations.AddField(
            model_name='machine',
            name='next_maintenance_date',
            field=models.DateField(blank=True, null=True, verbose_name='Дата следующего ТО'),
        ),
        migrations.AddField(
            model_name='machine',
            name='notes',
            field=models.TextField(blank=True, verbose_name='Примечание'),
        ),
        # Модель Material
        migrations.CreateModel(
            name='Material',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Название')),
                ('article', models.CharField(blank=True, max_length=50, verbose_name='Артикул')),
                ('category', models.CharField(choices=[('METAL', 'Металл'), ('TOOL', 'Инструмент'), ('CONSUMABLE', 'Расходные материалы')], default='METAL', max_length=20, verbose_name='Категория')),
                ('unit', models.CharField(default='кг', max_length=20, verbose_name='Единица измерения')),
                ('current_stock', models.DecimalField(decimal_places=2, default=0.0, max_digits=10, verbose_name='Текущий остаток')),
                ('min_stock', models.DecimalField(decimal_places=2, default=0.0, max_digits=10, verbose_name='Минимальный остаток')),
                ('location', models.CharField(blank=True, max_length=100, verbose_name='Место хранения')),
                ('notes', models.TextField(blank=True, verbose_name='Примечание')),
            ],
            options={
                'verbose_name': 'Материал',
                'verbose_name_plural': 'Материалы',
            },
        ),
        # Модель MaterialMovement
        migrations.CreateModel(
            name='MaterialMovement',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('material', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='movements', to='machines.material', verbose_name='Материал')),
                ('movement_type', models.CharField(choices=[('IN', 'Приход'), ('OUT', 'Расход'), ('SCRAP', 'Списание в брак')], max_length=10, verbose_name='Тип движения')),
                ('quantity', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Количество')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')),
                ('comment', models.CharField(blank=True, max_length=200, verbose_name='Комментарий')),
            ],
            options={
                'verbose_name': 'Движение материала',
                'verbose_name_plural': 'Движения материалов',
                'ordering': ['-created_at'],
            },
        ),
        # Модель Part
        migrations.CreateModel(
            name='Part',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Название детали')),
                ('article', models.CharField(blank=True, max_length=50, verbose_name='Артикул')),
                ('material', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='parts', to='machines.material', verbose_name='Материал')),
                ('time_norm', models.DecimalField(decimal_places=2, help_text='Норма времени в минутах', max_digits=6, verbose_name='Норма времени')),
                ('notes', models.TextField(blank=True, verbose_name='Примечание')),
            ],
            options={
                'verbose_name': 'Деталь',
                'verbose_name_plural': 'Детали',
            },
        ),
        # Модель FinishedGood
        migrations.CreateModel(
            name='FinishedGood',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('part', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='finished_goods', to='machines.part', verbose_name='Деталь')),
                ('quantity', models.IntegerField(default=0, verbose_name='Количество')),
                ('location', models.CharField(blank=True, max_length=100, verbose_name='Место хранения')),
                ('notes', models.TextField(blank=True, verbose_name='Примечание')),
            ],
            options={
                'verbose_name': 'Готовая продукция',
                'verbose_name_plural': 'Готовая продукция',
            },
        ),
    ]

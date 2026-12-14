from django.db import models


class Workshop(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название цеха")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Цех"
        verbose_name_plural = "Цеха"


class Machine(models.Model):
    STATUS_CHOICES = [
        ('WORKING', 'Работает'),
        ('IDLE', 'Простой'),
        ('FAULT', 'Авария'),
        ('OFF', 'Выключен'),
    ]
    number = models.IntegerField(unique=True, verbose_name="Номер станка")
    name = models.CharField(max_length=100, verbose_name="Название станка")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='OFF', verbose_name="Статус")
    workshop = models.ForeignKey(Workshop, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Цех")
    
    # Новые поля для TASK-04
    model_name = models.CharField(max_length=100, blank=True, verbose_name="Модель")
    serial_number = models.CharField(max_length=100, blank=True, verbose_name="Серийный номер")
    next_maintenance_date = models.DateField(null=True, blank=True, verbose_name="Дата следующего ТО")
    notes = models.TextField(blank=True, verbose_name="Примечание")

    def __str__(self):
        return f"Станок {self.number} - {self.name}"

    class Meta:
        verbose_name = "Станок"
        verbose_name_plural = "Станки"


class Material(models.Model):
    CATEGORY_CHOICES = [
        ('METAL', 'Металл'),
        ('TOOL', 'Инструмент'),
        ('CONSUMABLE', 'Расходные материалы'),
    ]
    
    name = models.CharField(max_length=100, verbose_name="Название")
    article = models.CharField(max_length=50, blank=True, verbose_name="Артикул")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='METAL', verbose_name="Категория")
    unit = models.CharField(max_length=20, default='кг', verbose_name="Единица измерения")
    current_stock = models.DecimalField(max_digits=10, decimal_places=2, default=0.0, verbose_name="Текущий остаток")
    min_stock = models.DecimalField(max_digits=10, decimal_places=2, default=0.0, verbose_name="Минимальный остаток")
    location = models.CharField(max_length=100, blank=True, verbose_name="Место хранения")
    notes = models.TextField(blank=True, verbose_name="Примечание")

    def __str__(self):
        return f"{self.name} ({self.article})" if self.article else self.name

    class Meta:
        verbose_name = "Материал"
        verbose_name_plural = "Материалы"


class MaterialMovement(models.Model):
    MOVEMENT_TYPE_CHOICES = [
        ('IN', 'Приход'),
        ('OUT', 'Расход'),
        ('SCRAP', 'Списание в брак'),
    ]
    
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='movements', verbose_name="Материал")
    movement_type = models.CharField(max_length=10, choices=MOVEMENT_TYPE_CHOICES, verbose_name="Тип движения")
    quantity = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Количество")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    comment = models.CharField(max_length=200, blank=True, verbose_name="Комментарий")

    def __str__(self):
        return f"{self.get_movement_type_display()} {self.quantity} {self.material.unit} - {self.material.name}"

    class Meta:
        verbose_name = "Движение материала"
        verbose_name_plural = "Движения материалов"
        ordering = ['-created_at']


class Part(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название детали")
    article = models.CharField(max_length=50, blank=True, verbose_name="Артикул")
    material = models.ForeignKey(Material, on_delete=models.SET_NULL, null=True, blank=True, related_name='parts', verbose_name="Материал")
    time_norm = models.DecimalField(max_digits=6, decimal_places=2, help_text="Норма времени в минутах", verbose_name="Норма времени")
    notes = models.TextField(blank=True, verbose_name="Примечание")

    def __str__(self):
        return f"{self.name} ({self.article})" if self.article else self.name

    class Meta:
        verbose_name = "Деталь"
        verbose_name_plural = "Детали"


class FinishedGood(models.Model):
    part = models.ForeignKey(Part, on_delete=models.CASCADE, related_name='finished_goods', verbose_name="Деталь")
    quantity = models.IntegerField(default=0, verbose_name="Количество")
    location = models.CharField(max_length=100, blank=True, verbose_name="Место хранения")
    notes = models.TextField(blank=True, verbose_name="Примечание")

    def __str__(self):
        return f"{self.part.name} - {self.quantity} шт."

    class Meta:
        verbose_name = "Готовая продукция"
        verbose_name_plural = "Готовая продукция"

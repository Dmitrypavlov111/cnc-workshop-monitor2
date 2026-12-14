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

    def __str__(self):
        return f"Станок {self.number} - {self.name}"

    class Meta:
        verbose_name = "Станок"
        verbose_name_plural = "Станки"

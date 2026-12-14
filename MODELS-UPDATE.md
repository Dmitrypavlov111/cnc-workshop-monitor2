# Обновление моделей — Добавлена InventoryLog ✅

## Что было сделано:

### Обновлён файл models.py
Обновлены все модели согласно предоставленному коду:

1. **Workshop** — Цех
2. **Machine** — Станок (с расширенными полями: model_name, serial_number, next_maintenance_date, notes)
3. **Material** — Материал (с категориями METAL, TOOL, CONSUMABLE)
4. **MaterialMovement** — Движение материала (IN, OUT, SCRAP)
5. **Part** — Деталь (с нормой времени)
6. **FinishedGood** — Готовая продукция
7. **InventoryLog** — **НОВАЯ МОДЕЛЬ** для истории изменений склада

### Новая модель: InventoryLog

Модель для логирования всех изменений остатков материалов:

**Поля:**
- `material` — FK на Material (какой материал изменился)
- `user` — FK на User (кто изменил, nullable)
- `change_amount` — DecimalField (на сколько изменилось, может быть + или -)
- `old_value` — DecimalField (было)
- `new_value` — DecimalField (стало)
- `created_at` — DateTimeField (автоматически при создании)
- `comment` — CharField(255, blank=True)

**Meta:**
- `verbose_name = "История склада"`
- `ordering = ['-created_at']` (новые записи сверху)

**Метод __str__:**
```python
def __str__(self):
    return f"{self.material.name}: {self.old_value} → {self.new_value} ({self.change_amount:+})"
```

### Создана миграция

Файл: `machines/migrations/0004_inventorylog.py`
- Создаёт таблицу InventoryLog
- Все поля с правильными типами и ограничениями
- Зависит от миграции 0003_seed_base_materials

### Обновлена админка

Файл: `machines/admin.py`
- Добавлен импорт `InventoryLog`
- Зарегистрирована модель `InventoryLogAdmin`
- Настройки:
  - `list_display`: material, user, change_amount, old_value, new_value, created_at, comment
  - `list_filter`: created_at, user
  - `search_fields`: material__name, comment
  - `date_hierarchy`: created_at
  - `readonly_fields`: все поля (только для просмотра, нельзя редактировать вручную)

## Структура изменений:

```
machines/
├── models.py                              # Обновлён: добавлена InventoryLog
├── admin.py                               # Обновлён: регистрация InventoryLogAdmin
└── migrations/
    └── 0004_inventorylog.py               # НОВАЯ миграция
```

## Назначение InventoryLog

Эта модель предназначена для:
1. **Аудита** — кто и когда изменил остаток материала
2. **Отслеживания** — история всех изменений (приход, расход, корректировки)
3. **Аналитики** — возможность построить отчёты по движению материалов
4. **Безопасности** — все изменения логируются и не могут быть удалены/изменены через админку

## Пример использования (в будущих задачах):

```python
# При изменении остатка материала
def update_material_stock(material, new_stock, user, comment=""):
    old_stock = material.current_stock
    change = new_stock - old_stock
    
    # Обновляем остаток
    material.current_stock = new_stock
    material.save()
    
    # Логируем изменение
    InventoryLog.objects.create(
        material=material,
        user=user,
        change_amount=change,
        old_value=old_stock,
        new_value=new_stock,
        comment=comment
    )
```

## Команды для применения:

```bash
# Применить миграцию
python manage.py migrate

# Проверить проект
python manage.py check

# Открыть админку
# http://127.0.0.1:8000/admin/
# Раздел "Машины" → "История склада"
```

## Следующие шаги:

Теперь, когда модель InventoryLog создана, можно реализовать:
1. Автоматическое логирование при изменении остатков материалов
2. Форму для ручного ввода корректировок остатков
3. Отчёты по истории изменений
4. Фильтрацию и поиск в истории склада

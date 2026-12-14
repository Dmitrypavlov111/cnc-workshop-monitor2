#!/bin/bash
# TASK-02: Git push instructions
# ============================================
# Выполните эти команды в терминале:
# ============================================

# 1. Создать новую ветку
git checkout -b task-02-dashboard-ui

# 2. Добавить изменённые и новые файлы
git add machines/views.py core/urls.py machines/templates/machines/dashboard.html

# 3. Коммит
git commit -m "TASK-02: Add workshop dashboard with 9 machines visual grid"

# 4. Пуш на GitHub
git push origin HEAD:task-02-dashboard-ui

# 5. Создать Pull Request на GitHub:
#    https://github.com/YOUR_USERNAME/cnc-workshop-monitor/compare/task-02-dashboard-ui

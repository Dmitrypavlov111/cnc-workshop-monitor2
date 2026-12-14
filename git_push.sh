#!/bin/bash
# Git commands for TASK-01

# Create and switch to new branch
git checkout -b task-01-django-init

# Add all Django backend files
git add requirements.txt manage.py core/ machines/ seed_data.py setup.sh .gitignore README.md

# Commit
git commit -m "TASK-01: Initialize Django, add Machine and Workshop models, seed 9 machines"

# Push to remote
git push origin HEAD:task-01-django-init

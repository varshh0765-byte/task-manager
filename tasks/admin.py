from django.contrib import admin
from .models import Project, Task, TaskComment
for m in (Project, Task, TaskComment):
    admin.site.register(m)

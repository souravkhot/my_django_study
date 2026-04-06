from django.contrib import admin
from .models import Task  # Import your Task model

admin.site.register(Task) # This line tells the Admin to show it!
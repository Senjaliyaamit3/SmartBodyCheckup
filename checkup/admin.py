from django.contrib import admin
from .models import HealthCheckup

@admin.register(HealthCheckup)
class HealthCheckupAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'user', 'age', 'gender',
        'height', 'weight', 'bmi', 'created_at'
    )
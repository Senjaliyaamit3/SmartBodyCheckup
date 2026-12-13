from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'user', 'prediction_type',
        'result', 'risk_probability', 'created_at'
    )
    list_filter = ('prediction_type', 'result', 'created_at')
    search_fields = ('user__username', 'user__email')
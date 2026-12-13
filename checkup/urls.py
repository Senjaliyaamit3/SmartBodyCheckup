from django.urls import path
from . import views

app_name = 'checkup'

urlpatterns = [
    path('', views.health_checkup, name='health_checkup'),
    path('health-report/', views.health_report, name='health_report'),
    path('bmi-calculator/', views.bmi_calculator, name='bmi_calculator'),
    path('download-report/<int:report_id>/',views.download_health_report,name='download_health_report'),
]
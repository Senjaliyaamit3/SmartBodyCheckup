from django.urls import path
from . import views

app_name = 'predictions'

urlpatterns = [
    path('', views.prediction_home, name='prediction_home'),
    path('diabetes/', views.diabetes_prediction, name='diabetes_prediction'),
    path('history/', views.prediction_history, name='prediction_history'),
    path("heart/",views.heart_prediction,name="heart_prediction"),
    path('history/',views.prediction_history,name='prediction_history'),
]
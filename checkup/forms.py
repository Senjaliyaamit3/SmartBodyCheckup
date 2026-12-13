
from django import forms
from .models import HealthCheckup


class HealthCheckupForm(forms.ModelForm):

    class Meta:
        model = HealthCheckup

        fields = [
            "age",
            "gender",
            "height",
            "weight",
            "systolic_bp",
            "diastolic_bp",
            "heart_rate",
            "glucose",
            "temperature",
            "spo2",
        ]

        widgets = {
            "age": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter age"
            }),
            "gender": forms.Select(
                choices=[
                    ("Male", "Male"),
                    ("Female", "Female"),
                    ("Other", "Other"),
                ],
                attrs={"class": "form-control"}
            ),
            "height": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Height in cm",
                "step": "0.1"
            }),
            "weight": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Weight in kg",
                "step": "0.1"
            }),
            "systolic_bp": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Systolic BP"
            }),
            "diastolic_bp": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Diastolic BP"
            }),
            "heart_rate": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Heart rate"
            }),
            "glucose": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Glucose level",
                "step": "0.1"
            }),
            "temperature": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Temperature",
                "step": "0.1"
            }),
            "spo2": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "SpO2 percentage",
                "step": "0.1"
            }),
        }

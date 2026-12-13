
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)


class HealthCheckup(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='health_checkups'
    )

    age = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(120)
        ]
    )

    gender = models.CharField(max_length=20)

    # Height in centimeters
    height = models.FloatField(
        validators=[MinValueValidator(1)]
    )

    # Weight in kilograms
    weight = models.FloatField(
        validators=[MinValueValidator(1)]
    )

    systolic_bp = models.PositiveIntegerField()
    diastolic_bp = models.PositiveIntegerField()

    heart_rate = models.PositiveIntegerField()

    # Blood glucose (mg/dL)
    glucose = models.FloatField(
        validators=[MinValueValidator(0)]
    )

    temperature = models.FloatField()
    spo2 = models.FloatField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    bmi = models.FloatField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

        indexes = [
            models.Index(
                fields=['user', '-created_at'],
                name='checkup_user_date_idx'
            ),
        ]

    def calculate_bmi(self):

        height_m = self.height / 100

        if height_m <= 0:
            raise ValueError("Height must be positive")

        return round(
            self.weight / (height_m ** 2), 2
        )

    @property
    def bmi_category(self):

        bmi = self.bmi

        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    def save(self, *args, **kwargs):

        self.bmi = self.calculate_bmi()

        update_fields = kwargs.get('update_fields')

        if update_fields is not None:
            kwargs['update_fields'] = set(update_fields) | {'bmi'}

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.created_at}"

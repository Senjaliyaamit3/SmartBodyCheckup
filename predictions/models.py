
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)


class Prediction(models.Model):

    PREDICTION_CHOICES = [
        ('Diabetes', 'Diabetes'),
        ('Heart Disease', 'Heart Disease'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='predictions'
    )

    checkup = models.ForeignKey(
        'checkup.HealthCheckup',
        on_delete=models.SET_NULL,
        related_name='predictions',
        null=True,
        blank=True
    )

    prediction_type = models.CharField(
        max_length=50,
        choices=PREDICTION_CHOICES
    )

    result = models.CharField(max_length=100)

    risk_probability = models.FloatField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        ordering = ['-created_at']

        indexes = [
            models.Index(
                fields=['user', '-created_at'],
                name='prediction_user_date_idx'
            ),
            models.Index(
                fields=['prediction_type'],
                name='prediction_type_idx'
            ),
        ]

    def __str__(self):
        return f"{self.prediction_type} - {self.result}"

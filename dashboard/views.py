
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

from checkup.models import HealthCheckup
from predictions.models import Prediction


def home(request):
    return render(request, 'dashboard/home.html')


@login_required(login_url='login')
def user_dashboard(request):

    user = request.user

    # ==================================
    # Total Checkups
    # ==================================

    total_checkups = HealthCheckup.objects.filter(
        user=user
    ).count()

    # ==================================
    # Latest Checkup
    # ==================================

    latest_checkup = HealthCheckup.objects.filter(
        user=user
    ).order_by('-created_at').first()

    # ==================================
    # Recent Checkup History Pagination
    # Only 5 records per page
    # ==================================

    checkup_list = HealthCheckup.objects.filter(
        user=user
    ).order_by('-created_at')

    checkup_paginator = Paginator(checkup_list, 5)

    checkup_page_number = request.GET.get('checkup_page')

    recent_checkups = checkup_paginator.get_page(
        checkup_page_number
    )

    # ==================================
    # BMI History for Chart
    # Latest 20 records
    # ==================================

    bmi_records = list(
        HealthCheckup.objects.filter(
            user=user
        ).order_by('-created_at')[:20]
    )

    bmi_records.reverse()

    bmi_labels = [
        record.created_at.strftime('%d %b')
        for record in bmi_records
    ]

    bmi_values = [
        record.bmi
        for record in bmi_records
    ]

    # ==================================
    # ML Prediction History
    # ==================================

    predictions = Prediction.objects.filter(
        user=user
    ).order_by('-created_at')

    # Diabetes Count
    diabetes_count = predictions.filter(
        prediction_type__iexact='Diabetes'
    ).count()

    # Heart Disease Count
    heart_count = predictions.filter(
        prediction_type__iexact='Heart Disease'
    ).count()

    # ==================================
    # Recent ML Assessments Pagination
    # Only 5 records per page
    # ==================================

    prediction_paginator = Paginator(
        predictions,
        5
    )

    prediction_page_number = request.GET.get(
        'prediction_page'
    )

    recent_predictions = prediction_paginator.get_page(
        prediction_page_number
    )

    # ==================================
    # Dashboard Context
    # ==================================

    context = {
        'total_checkups': total_checkups,
        'latest_checkup': latest_checkup,

        'recent_checkups': recent_checkups,
        'recent_predictions': recent_predictions,

        'bmi_labels': bmi_labels,
        'bmi_values': bmi_values,

        'diabetes_count': diabetes_count,
        'heart_count': heart_count,
    }

    return render(
        request,
        'dashboard/user_dashboard.html',
        context
    )

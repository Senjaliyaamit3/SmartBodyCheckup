from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import HealthCheckupForm
from .models import HealthCheckup
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4




@login_required(login_url="login")
def health_checkup(request):

    if request.method == "POST":
        form = HealthCheckupForm(request.POST)

        if form.is_valid():
            checkup = form.save(commit=False)
            checkup.user = request.user
            checkup.save()

            return render(
                request,
                "checkup/health_checkup.html",
                {
                    "form": HealthCheckupForm(),
                    "checkup": checkup,
                    "show_result": True
                }
            )

    else:
        form = HealthCheckupForm()

    return render(
        request,
        "checkup/health_checkup.html",
        {
            "form": form,
            "checkup": None,
            "show_result": False
        }
    )


@login_required(login_url='login')
def bmi_calculator(request):
    bmi = None
    category = None

    if request.method == 'POST':
        try:
            height = float(request.POST.get('height'))
            weight = float(request.POST.get('weight'))

            if height <= 0 or weight <= 0:
                raise ValueError

            height_m = height / 100
            bmi = round(weight / (height_m ** 2), 2)

            if bmi < 18.5:
                category = "Underweight"
            elif bmi < 25:
                category = "Normal Weight"
            elif bmi < 30:
                category = "Overweight"
            else:
                category = "Obese"

        except (TypeError, ValueError):
            category = "Please enter valid height and weight."

    return render(
        request,
        'checkup/bmi_calculator.html',
        {
            'bmi': bmi,
            'category': category,
        }
    )


@login_required(login_url='login')
def health_report(request):
    reports = HealthCheckup.objects.filter(
        user=request.user
    ).order_by('-created_at')

    context = {
        'reports': reports,
    }

    return render(
        request,
        'checkup/health_report.html',
        context
    )

@login_required(login_url='login')
def download_health_report(request, report_id):
    from django.http import HttpResponse
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.platypus import (
        SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    )
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    from reportlab.lib.units import mm

    try:
        report = HealthCheckup.objects.get(
            id=report_id,
            user=request.user
        )
    except HealthCheckup.DoesNotExist:
        return HttpResponse("Health report not found.", status=404)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = (
        f'attachment; filename="Health_Report_{report.id}.pdf"'
    )

    doc = SimpleDocTemplate(
        response,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        'ReportTitle',
        parent=styles['Title'],
        fontSize=21,
        leading=26,
        textColor=colors.white,
        alignment=TA_CENTER,
        spaceAfter=5
    )

    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.white,
        alignment=TA_CENTER
    )

    heading_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontSize=13,
        textColor=colors.HexColor('#1769AA'),
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        'NormalText',
        parent=styles['Normal'],
        fontSize=9,
        leading=13
    )

    story = []

    # Main Header
    header_data = [[
        Paragraph("SMART BODY CHECKUP", title_style)
    ], [
        Paragraph("PERSONAL HEALTH ASSESSMENT REPORT", subtitle_style)
    ]]

    header_table = Table(
        header_data,
        colWidths=[174 * mm],
        rowHeights=[17 * mm, 10 * mm]
    )

    header_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1769AA')),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))

    story.append(header_table)
    story.append(Spacer(1, 10 * mm))

    # Patient Information
    story.append(Paragraph("1. PATIENT INFORMATION", heading_style))

    patient_data = [
        ['Patient Username', request.user.username,
         'Report ID', str(report.id)],

        ['Email Address', request.user.email or 'Not Available',
         'Report Date', report.created_at.strftime('%d-%m-%Y')],

        ['Age', f"{report.age} Years",
         'Gender', str(report.gender)],
    ]

    patient_table = Table(
        patient_data,
        colWidths=[35 * mm, 52 * mm, 35 * mm, 52 * mm]
    )

    patient_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#EAF2F8')),
        ('BACKGROUND', (2, 0), (2, -1), colors.HexColor('#EAF2F8')),
        ('GRID', (0, 0), (-1, -1), 0.6, colors.HexColor('#BFCAD5')),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('TOPPADDING', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 9),
    ]))

    story.append(patient_table)
    story.append(Spacer(1, 5 * mm))

    # Health Parameters
    story.append(Paragraph("2. HEALTH PARAMETERS", heading_style))

    health_data = [
        ['No.', 'Health Parameter', 'Recorded Value', 'Unit'],

        ['1', 'Height', str(report.height), 'cm'],
        ['2', 'Weight', str(report.weight), 'kg'],
        ['3', 'Body Mass Index (BMI)', str(report.bmi), 'kg/m²'],
        ['4', 'Systolic Blood Pressure', str(report.systolic_bp), 'mmHg'],
        ['5', 'Diastolic Blood Pressure', str(report.diastolic_bp), 'mmHg'],
        ['6', 'Heart Rate', str(report.heart_rate), 'BPM'],
        ['7', 'Blood Glucose', str(report.glucose), 'mg/dL'],
        ['8', 'Body Temperature', str(report.temperature), '°F'],
        ['9', 'Oxygen Saturation (SpO2)', str(report.spo2), '%'],
    ]

    health_table = Table(
        health_data,
        colWidths=[15 * mm, 75 * mm, 42 * mm, 42 * mm],
        repeatRows=1
    )

    health_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1769AA')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 0.6, colors.HexColor('#C9D3DD')),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor('#F1F6FA')
        ]),
        ('TOPPADDING', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 9),
    ]))

    story.append(health_table)
    story.append(Spacer(1, 8 * mm))

    # BMI Summary
    story.append(Paragraph("3. BMI SUMMARY", heading_style))

    bmi_value = report.bmi

    if bmi_value is None:
        bmi_category = "Not Available"
    elif bmi_value < 18.5:
        bmi_category = "Underweight"
    elif bmi_value < 25:
        bmi_category = "Normal Weight"
    elif bmi_value < 30:
        bmi_category = "Overweight"
    else:
        bmi_category = "Obese"

    bmi_data = [
        ['BMI Value', 'BMI Category'],
        [
            str(round(bmi_value, 2)) if bmi_value is not None else 'N/A',
            bmi_category
        ]
    ]

    bmi_table = Table(
        bmi_data,
        colWidths=[87 * mm, 87 * mm]
    )

    bmi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1769AA')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.6, colors.HexColor('#BFCAD5')),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#EAF5FF')),
        ('TOPPADDING', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 11),
    ]))

    story.append(bmi_table)
    story.append(Spacer(1, 12 * mm))

    # Footer
    footer_text = (
        "IMPORTANT NOTE: This report is generated by Smart Body Checkup "
        "for informational and educational purposes only. It is not a "
        "medical diagnosis. Please consult a qualified healthcare "
        "professional for medical interpretation and advice."
    )

    story.append(Paragraph(footer_text, normal_style))
    story.append(Spacer(1, 5 * mm))

    story.append(Paragraph(
        "<b>Smart Body Checkup</b> | Your Health, Our Priority",
        ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=9,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#1769AA')
        )
    ))

    doc.build(story)

    return response
from django import forms


class DiabetesPredictionForm(forms.Form):

    pregnancies = forms.IntegerField(
        min_value=0,
        label="Pregnancies"
    )

    glucose = forms.FloatField(
        min_value=1,
        label="Glucose Level"
    )

    blood_pressure = forms.FloatField(
        min_value=1,
        label="Blood Pressure"
    )

    skin_thickness = forms.FloatField(
        min_value=0,
        label="Skin Thickness"
    )

    insulin = forms.FloatField(
        min_value=0,
        label="Insulin"
    )

    bmi = forms.FloatField(
        min_value=1,
        label="BMI"
    )

    diabetes_pedigree = forms.FloatField(
        min_value=0,
        label="Diabetes Pedigree Function"
    )

    age = forms.IntegerField(
        min_value=1,
        label="Age"
    )

class HeartPredictionForm(forms.Form):

    age = forms.IntegerField(
        min_value=1,
        max_value=120,
        label="Age"
    )

    sex = forms.ChoiceField(
        choices=[
            ("1", "Male"),
            ("0", "Female"),
        ],
        label="Sex"
    )

    cp = forms.ChoiceField(
        choices=[
            ("1", "Typical Angina"),
            ("2", "Atypical Angina"),
            ("3", "Non-anginal Pain"),
            ("4", "Asymptomatic"),
        ],
        label="Chest Pain Type"
    )

    trestbps = forms.IntegerField(
        min_value=1,
        label="Resting Blood Pressure (mm Hg)"
    )

    chol = forms.IntegerField(
        min_value=1,
        label="Serum Cholesterol (mg/dl)"
    )

    fbs = forms.ChoiceField(
        choices=[
            ("1", "Greater than 120 mg/dl"),
            ("0", "120 mg/dl or below"),
        ],
        label="Fasting Blood Sugar"
    )

    restecg = forms.ChoiceField(
        choices=[
            ("0", "Normal"),
            ("1", "ST-T Wave Abnormality"),
            ("2", "Left Ventricular Hypertrophy"),
        ],
        label="Resting ECG"
    )

    thalach = forms.IntegerField(
        min_value=1,
        label="Maximum Heart Rate Achieved"
    )

    exang = forms.ChoiceField(
        choices=[
            ("1", "Yes"),
            ("0", "No"),
        ],
        label="Exercise Induced Angina"
    )

    oldpeak = forms.FloatField(
        min_value=0,
        label="Oldpeak"
    )

    slope = forms.ChoiceField(
        choices=[
            ("1", "Upsloping"),
            ("2", "Flat"),
            ("3", "Downsloping"),
        ],
        label="Slope"
    )

    ca = forms.ChoiceField(
        choices=[
            ("0", "0"),
            ("1", "1"),
            ("2", "2"),
            ("3", "3"),
        ],
        label="Major Vessels (CA)"
    )

    thal = forms.ChoiceField(
        choices=[
            ("3", "Normal"),
            ("6", "Fixed Defect"),
            ("7", "Reversible Defect"),
        ],
        label="Thalassemia"
    )
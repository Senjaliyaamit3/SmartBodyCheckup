from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .forms import DiabetesPredictionForm, HeartPredictionForm
from .services import predict_diabetes, predict_heart
from .models import Prediction



def prediction_home(request):
    return render(
        request,
        "predictions/prediction_home.html"
    )



@login_required(login_url="login")
def diabetes_prediction(request):
    result = None

    if request.method == "POST":
        form = DiabetesPredictionForm(request.POST)

        if form.is_valid():
            patient_data = {
                "Pregnancies": form.cleaned_data["pregnancies"],
                "Glucose": form.cleaned_data["glucose"],
                "BloodPressure": form.cleaned_data["blood_pressure"],
                "SkinThickness": form.cleaned_data["skin_thickness"],
                "Insulin": form.cleaned_data["insulin"],
                "BMI": form.cleaned_data["bmi"],
                "DiabetesPedigreeFunction": form.cleaned_data["diabetes_pedigree"],
                "Age": form.cleaned_data["age"],
            }

            prediction = predict_diabetes(patient_data)

            prediction_result = (
                "Positive class predicted"
                if prediction["prediction"] == 1
                else "Negative class predicted"
            )

            Prediction.objects.create(
                user=request.user,
                checkup=None,
                prediction_type="Diabetes",
                result=prediction_result,
                risk_probability=prediction["probability"]
            )

            result = {
                "status": prediction_result,
                "probability": prediction["probability"],
                "saved": True,
            }

    else:
        form = DiabetesPredictionForm()

    return render(
        request,
        "predictions/diabetes_form.html",
        {"form": form, "result": result}
    )


@login_required(login_url='login')
def prediction_history(request):

    selected_type = request.GET.get('type', 'all')

    if selected_type not in ['all', 'heart', 'diabetes']:
        selected_type = 'all'

    predictions = Prediction.objects.filter(
        user=request.user
    ).order_by('-created_at')

    if selected_type == 'heart':
        predictions = predictions.filter(
            prediction_type='Heart Disease'
        )

    elif selected_type == 'diabetes':
        predictions = predictions.filter(
            prediction_type='Diabetes'
        )

    context = {
        'predictions': predictions,
        'selected_type': selected_type,
    }

    return render(
        request,
        'predictions/prediction_history.html',
        context
    )
@login_required(login_url='login')
def heart_prediction(request):
    result = None

    if request.method == "POST":
        form = HeartPredictionForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            patient_data = {
                "age": data["age"],
                "sex": int(data["sex"]),
                "cp": int(data["cp"]),
                "trestbps": data["trestbps"],
                "chol": data["chol"],
                "fbs": int(data["fbs"]),
                "restecg": int(data["restecg"]),
                "thalach": data["thalach"],
                "exang": int(data["exang"]),
                "oldpeak": data["oldpeak"],
                "slope": int(data["slope"]),
                "ca": int(data["ca"]),
                "thal": int(data["thal"]),
            }

            prediction = predict_heart(patient_data)

            prediction_result = (
                "Positive class predicted"
                if prediction["prediction"] == 1
                else "Negative class predicted"
            )

            Prediction.objects.create(
                user=request.user,
                checkup=None,
                prediction_type="Heart Disease",
                result=prediction_result,
                risk_probability=prediction["probability"]
            )

            result = {
                "status": prediction_result,
                "probability": prediction["probability"],
                "saved": True,
            }

    else:
        form = HeartPredictionForm()

    return render(
        request,
        "predictions/heart_form.html",
        {"form": form, "result": result}
    )

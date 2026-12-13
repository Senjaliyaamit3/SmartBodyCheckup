
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

from .models import UserProfile


# =====================================
# REGISTRATION FORM
# =====================================

class RegisterForm(forms.Form):

    first_name = forms.CharField(max_length=50)

    last_name = forms.CharField(max_length=50)

    username = forms.CharField(max_length=150)

    email = forms.EmailField()

    phone = forms.CharField(max_length=15)

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():

            label = field.label or field_name.replace(
                '_', ' '
            ).title()

            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {label}'
            })

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "Username already exists."
            )

        return username

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Email already registered."
            )

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm = cleaned_data.get('confirm_password')

        if password and confirm and password != confirm:
            self.add_error(
                'confirm_password',
                "Passwords do not match."
            )

        if password:
            try:
                validate_password(password)
            except forms.ValidationError as error:
                self.add_error('password', error)

        return cleaned_data


# =====================================
# USER BASIC INFORMATION FORM
# =====================================

class UserBasicInfoForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'first_name',
            'last_name',
            'email',
        ]

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter First Name'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Last Name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Email Address'
            }),
        }

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(
            email__iexact=email
        ).exclude(pk=self.instance.pk).exists():

            raise forms.ValidationError(
                "This email is already registered."
            )

        return email


# =====================================
# USER PROFILE FORM
# =====================================

class UserProfileForm(forms.ModelForm):

    class Meta:
        model = UserProfile

        fields = [
            'phone',
            'date_of_birth',
            'gender',
            'address',
            'profile_picture',
        ]

        widgets = {

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Phone Number'
            }),

            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-select'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter Your Address'
            }),

            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()

        if phone and not phone.replace('+', '').isdigit():
            raise forms.ValidationError(
                "Enter a valid phone number."
            )

        return phone

    def clean_date_of_birth(self):
        dob = self.cleaned_data.get('date_of_birth')

        if dob and dob > __import__('datetime').date.today():
            raise forms.ValidationError(
                "Date of birth cannot be in the future."
            )

        return dob

    def clean_profile_picture(self):
        picture = self.cleaned_data.get('profile_picture')

        if picture and picture.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "Profile picture size must be less than 5 MB."
            )

        return picture

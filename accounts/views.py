from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from datetime import timedelta

from .models import UserProfile, EmailOTP
from .forms import RegisterForm
from .email_service import generate_email_otp
from .forms import UserProfileForm, UserBasicInfoForm


# 1. USER REGISTRATION

def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            data = form.cleaned_data

            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                is_active=False
            )
            UserProfile.objects.create(
                user=user,
                phone=data['phone'],
                email_verified=False
            )

            profile, created = UserProfile.objects.get_or_create(
                user=user
            )

            profile.email_verified = True
            profile.save()

            request.session['pending_user_id'] = user.id

            try:
                generate_email_otp(user)
            except Exception:
                user.delete()
                request.session.pop('pending_user_id', None)
                messages.error(
                    request,
                    "Email could not be sent. Please check email settings."
                )
                return redirect('register')

            messages.success(
                request,
                "OTP sent successfully to your email."
            )

            return redirect('verify_otp')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# 2. OTP VERIFICATION

def verify_otp_view(request):

    user_id = request.session.get('pending_user_id')

    if not user_id:
        return redirect('register')

    try:
        user = User.objects.get(
            id=user_id,
            is_active=False
        )
    except User.DoesNotExist:
        request.session.pop('pending_user_id', None)
        return redirect('register')

    if request.method == "POST":

        otp = request.POST.get('otp', '').strip()

        record = EmailOTP.objects.filter(
            user=user,
            verified=False
        ).order_by('-created_at').first()

        if not record:
            messages.error(request, "OTP not found.")
            return redirect('verify_otp')

        if record.is_expired():
            messages.error(request, "OTP expired. Resend OTP.")
            return redirect('verify_otp')

        if record.attempts >= 5:
            messages.error(
                request,
                "Maximum attempts reached. Resend OTP."
            )
            return redirect('verify_otp')

        record.attempts += 1
        record.save(update_fields=['attempts'])

        if check_password(otp, record.otp):

            record.verified = True
            record.save(update_fields=['verified'])

            user.is_active = True
            user.save(update_fields=['is_active'])

            UserProfile.objects.get_or_create(
                user=user,
                defaults={
                    'phone': '',
                    'email_verified': True
                }
            )

            request.session.pop('pending_user_id', None)

            messages.success(
                request,
                "Email verified successfully. Please login."
            )

            return redirect('login')

        messages.error(request, "Invalid OTP.")

    return render(
        request,
        'accounts/verify_otp.html'
    )


# 3. RESEND OTP

def resend_otp_view(request):

    if request.method != "POST":
        return redirect('verify_otp')

    user_id = request.session.get('pending_user_id')

    if not user_id:
        return redirect('register')

    try:
        user = User.objects.get(
            id=user_id,
            is_active=False
        )
    except User.DoesNotExist:
        return redirect('register')

    latest = EmailOTP.objects.filter(
        user=user
    ).order_by('-created_at').first()

    if latest and timezone.now() < latest.created_at + timedelta(seconds=60):
        messages.error(
            request,
            "Please wait 60 seconds before requesting another OTP."
        )
        return redirect('verify_otp')

    try:
        generate_email_otp(user)
        messages.success(request, "New OTP sent successfully.")
    except Exception:
        messages.error(request, "Unable to send OTP. Try again later.")

    return redirect('verify_otp')


# 4. USER LOGIN

def login_view(request):

    if request.method == "POST":

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_active:
                login(request, user)

                return redirect('user_dashboard')

        messages.error(
            request,
            "Invalid login details or email not verified."
        )

    return render(
        request,
        'accounts/login.html'
    )


# 5. USER LOGOUT

@login_required
def logout_view(request):

    if request.method == "POST":
        logout(request)

    return redirect('login')


# 6. FORGOT PASSWORD

def forgot_password_view(request):

    if request.method == "POST":

        email = request.POST.get('email', '').strip()

        user = User.objects.filter(
            email__iexact=email,
            is_active=True
        ).first()

        if user:

            uid = urlsafe_base64_encode(
                force_bytes(user.pk)
            )

            token = default_token_generator.make_token(user)

            reset_url = request.build_absolute_uri(
                reverse(
                    'reset_password',
                    kwargs={
                        'uidb64': uid,
                        'token': token
                    }
                )
            )

            send_mail(
                "Smart Body Checkup - Password Reset",
                f"Click this link to reset your password:\n{reset_url}",
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=False
            )

        messages.success(
            request,
            "If the account exists, password reset instructions have been sent."
        )

        return redirect('forgot_password')

    return render(
        request,
        'accounts/forgot_password.html'
    )


# 7. RESET PASSWORD

def reset_password_view(request, uidb64, token):

    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid, is_active=True)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is None or not default_token_generator.check_token(user, token):
        messages.error(request, "Invalid or expired reset link.")
        return redirect('forgot_password')

    if request.method == "POST":

        password = request.POST.get('password', '')
        confirm = request.POST.get('confirm_password', '')

        from django.contrib.auth.password_validation import validate_password
        from django.core.exceptions import ValidationError

        if password != confirm:
            messages.error(request, "Passwords do not match.")

        else:
            try:
                validate_password(password, user)
                user.set_password(password)
                user.save()

                messages.success(
                    request,
                    "Password reset successful. Please login."
                )

                return redirect('login')

            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)

    return render(
        request,
        'accounts/reset_password.html'
    )
@login_required(login_url='login')
def my_profile(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        basic_form = UserBasicInfoForm(
            request.POST,
            instance=request.user
        )

        profile_form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if basic_form.is_valid() and profile_form.is_valid():

            basic_form.save()
            profile_form.save()

            messages.success(
                request,
                "Your profile has been updated successfully!"
            )

            return redirect('my_profile')

        else:
            messages.error(
                request,
                "Please correct the errors below."
            )

    else:

        basic_form = UserBasicInfoForm(
            instance=request.user
        )

        profile_form = UserProfileForm(
            instance=profile
        )

    context = {
        'basic_form': basic_form,
        'profile_form': profile_form,
        'profile': profile,
    }

    return render(
        request,
        'accounts/profile.html',
        context
    )


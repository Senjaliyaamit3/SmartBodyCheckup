
from django.urls import path
from . import views

urlpatterns = [

    # Registration
    path(
        'register/',
        views.register_view,
        name='register'
    ),

    # Email OTP Verification
    path(
        'verify-otp/',
        views.verify_otp_view,
        name='verify_otp'
    ),

    path(
        'resend-otp/',
        views.resend_otp_view,
        name='resend_otp'
    ),

    # Login / Logout
    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    # Password Reset
    path(
        'forgot-password/',
        views.forgot_password_view,
        name='forgot_password'
    ),

    path(
        'reset-password/<uidb64>/<token>/',
        views.reset_password_view,
        name='reset_password'
    ),

    # My Profile
    path(
        'my-profile/',
        views.my_profile,
        name='my_profile'
    ),

]

from django.urls import path
from django.views.generic import RedirectView
from .views import (
    login_view,
    signup,
    verify_otp,
    resend_otp,
    logout_view,
    profile,
)

urlpatterns = [
    path('login/', login_view, name='login'),
    path('signup/', signup, name='signup'),
    path('register/', RedirectView.as_view(pattern_name='signup', permanent=True)),
    path('verify-otp/', verify_otp, name='verify_otp'),
    path('resend-otp/', resend_otp, name='resend_otp'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile, name='profile'),
]



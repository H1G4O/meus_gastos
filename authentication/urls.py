from django.urls import path
from .views import RegistrationView, UsernameRegistrationView,EmailRegistrationView
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    path('register/', 
         RegistrationView.as_view(), 
         name="register"),
         
    path('validate_username/', 
         csrf_exempt(UsernameRegistrationView.as_view()), 
         name="validate_username"),

    path('validate_email/', 
             csrf_exempt(EmailRegistrationView.as_view()), 
             name="validate_email")
]

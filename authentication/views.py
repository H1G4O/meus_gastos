from django.shortcuts import render
from django.views import View
import json
from django.http import JsonResponse
from django.contrib.auth.models import User
from validate_email import validate_email
from django.contrib import messages
from django.core.mail import EmailMessage

# Create your views here.
class UsernameRegistrationView(View):
    def post(self, request):
        data = json.loads(request.body)
        username = data['username']
        
        if not username.isalnum():
            return JsonResponse({'username_error':'Username can only contain letters and numbers.'}, status = 400)
        if User.objects.filter(username = username):
            return JsonResponse({'username_error':'Sorry, this username is alredy in use!'}, status = 400)


        return JsonResponse({'username_valid': True})

class EmailRegistrationView(View):
    def post(self, request):
        data = json.loads(request.body)
        email = data['email']

        if not validate_email(email):
            return JsonResponse({'email_error':'Email is invalid'}, status = 400)
        if User.objects.filter(email = email):
            return JsonResponse({'email_error':'Sorry, this email is alredy in use!'}, status = 400)


        return JsonResponse({'email_valid': True})
    
class RegistrationView(View):
    def get(self, request):
        return render(request, 'authentication/register.html')

    def post(self, request):
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        context = {'fieldValues' : request.POST}

        if not User.objects.filter(username = username).exists():
            if not User.objects.filter(email = email).exists():
                if len(password)<6:
                    messages.error(request, "Password too short.")
                    return render(request, 'authentication/register.html', context)

                user = User.objects.create_user(username = username, email = email)
                user.set_password(password)
                user.is_active = False
                user.save()

                email_subject = "Activate your account!"
                email_body = ""
                email = EmailMessage(
                    email_subject,
                    email_body,
                    'noreply@gootinho.com',
                    [email]
                )

                messages.success(request, "Account created!")
                return render(request, 'authentication/register.html')
            
        return render(request, 'authentication/register.html')
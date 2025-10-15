from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login

def home(request):
    return render(request, 'main/index.html')

def register_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Пользователь с таким именем уже существует')
            return redirect(request, 'main/register.html')
        else:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password
            )
            user.save()

            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')

    return render(request, 'main/register.html')


def login_view(request):
    return render(request, 'main/login.html')


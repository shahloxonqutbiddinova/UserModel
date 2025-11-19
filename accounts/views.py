from django.shortcuts import render, redirect
from .models import User
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout

from .forms import UserForm

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)

            return redirect("home")
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

def register_view(request):
    form = UserForm()

    if request.method == 'POST':
        data = UserForm(request.POST)
        if data.is_valid():
            data.save()

            return redirect("login")

    return render(request, 'register.html', {'form': form})

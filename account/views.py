from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

from account.forms import UserCreateForm, LoginForm


def create_user(request):
    if request.method == "POST":
        form = UserCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreateForm()
    return render(request, 'account/create_user.html', {'form': form})

def login_user(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                return redirect('home')
            else:
                form.add_error(None, "Username yoki parol noto‘g‘ri")

    else:
        form = LoginForm()
    return render(request, 'account/login.html', {'form': form})


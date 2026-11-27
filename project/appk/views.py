from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import UserWithPhoneCreationForm
from .models import Application, Course

class MyRegistrationView(CreateView):
    form_class = UserWithPhoneCreationForm
    template_name = "register.html" 
    success_url = reverse_lazy('login')

# 2. Вход
def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Неверный логин или пароль")
    return render(request, 'login.html')

def dashboard_view(request):
    if not request.user.is_authenticated: 
        return redirect('login')
        
    if request.method == 'POST' and 'course' in request.POST:
        Application.objects.create(
            user=request.user,
            course_id=request.POST.get('course'),
            start_date=request.POST.get('date'),
            payment=request.POST.get('payment')
        )
        return redirect('dashboard')

    if request.method == 'POST' and 'app_id' in request.POST:
        app = Application.objects.get(id=request.POST.get('app_id'))
        if app.user == request.user and app.status == 'Обучение завершено':
            app.review = request.POST.get('review')
            app.save()
        return redirect('dashboard')

    apps = Application.objects.filter(user=request.user)
    courses = Course.objects.all()
    return render(request, 'dashboard.html', {'apps': apps, 'courses': courses})

def logout_view(request):
    logout(request)
    return redirect('login')
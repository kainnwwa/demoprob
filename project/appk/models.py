from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import UserWithPhoneCreationForm
from .models import Application, Course, UserWithPhone

class MyRegistrationView(CreateView):
    form_class = UserWithPhoneCreationForm
    template_name = "registration.html"
    success_url = reverse_lazy('login')

def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Неверный логин или пароль")
    return render(request, 'login.html')

def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
        
    if request.method == 'POST' and 'course_id' in request.POST:
        Application.objects.create(
            user=request.user, 
            course_id=request.POST.get('course_id'), 
            start_date=request.POST.get('start_date'),
            payment_method=request.POST.get('payment')
        )
        return redirect('dashboard')

    if request.method == 'POST' and 'app_id' in request.POST:
        app = Application.objects.get(id=request.POST.get('app_id'))
        if app.user == request.user and app.status == 'Обучение завершено':
            app.review_text = request.POST.get('review_text')
            app.save()
        return redirect('dashboard')

    apps = Application.objects.filter(user=request.user).order_by('-created_at')
    courses = Course.objects.all()
    return render(request, 'dashboard.html', {'apps': apps, 'courses': courses})

def admin_view(request):
    if request.method == 'POST' and 'login' in request.POST:
        if request.POST.get('login') == 'Admin26' and request.POST.get('password') == 'Demo20':
            request.session['is_admin'] = True
            return redirect('admin_panel')
        else:
            messages.error(request, "Неверный логин или пароль администратора")
            
    if not request.session.get('is_admin'):
        return render(request, 'admin_login.html')

    if request.method == 'POST' and 'app_id' in request.POST:
        app = Application.objects.get(id=request.POST.get('app_id'))
        app.status = request.POST.get('status')
        app.save()
        return redirect('admin_panel')

    apps = Application.objects.all().order_by('-created_at')
    return render(request, 'admin_panel.html', {'apps': apps})
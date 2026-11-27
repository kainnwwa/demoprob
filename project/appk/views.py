from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import UserWithPhoneCreationForm
from .models import Application, Course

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

def logout_view(request):
    logout(request)
    return redirect('login')

def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
        
   
    if request.method == 'POST':
        Application.objects.create(
            user=request.user, 
            course_id=request.POST.get('course'), 
            start_date=request.POST.get('start_date'),
            payment_method=request.POST.get('payment')
        )
        messages.success(request, "Заявка отправлена!")
        return redirect('dashboard')

    
    apps = Application.objects.filter(user=request.user).order_by('-created_at')
    courses = Course.objects.all()
    return render(request, 'dashboard.html', {'apps': apps, 'courses': courses})
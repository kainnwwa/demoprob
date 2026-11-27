from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin-django/', admin.site.urls), 
    path('', views.login_view, name='login'),
    path('register/', views.MyRegistrationView.as_view(), name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # Наши пути для админа
    path('admin-panel/', views.admin_view, name='admin_panel'), # Сюда заходим, тут и вход, и панель
]
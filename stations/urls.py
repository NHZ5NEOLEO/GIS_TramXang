# stations/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views # <-- Import view có sẵn của Django
from . import views

urlpatterns = [
    path('', views.ban_do_tram_xang, name='index'),
    path('register/', views.dang_ky, name='register'),
    
    # URL cho trang chi tiết (Vd: /tram/1)
    path('tram/<int:tram_id>/', views.chi_tiet_tram, name='chi_tiet'),

    # URL Đăng nhập / Đăng xuất (Dùng view có sẵn, đỡ phải viết code)
    path('login/', auth_views.LoginView.as_view(template_name='stations/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='index'), name='logout'),
]
from django.shortcuts import render, redirect, get_object_or_404
from .models import TramXang
from django.contrib.auth import login

# --- SỬA DÒNG NÀY ---
# Thay vì import DangKyForm, ta import UserCreationForm có sẵn
from django.contrib.auth.forms import UserCreationForm 
# --------------------

# 1. VIEW BẢN ĐỒ
def ban_do_tram_xang(request):
    tram_list = TramXang.objects.all()
    ds_tram_json = list(tram_list.values('id', 'ten_tram', 'dia_chi', 'vi_do', 'kinh_do'))
    context = {
        'ds_tram': tram_list,          
        'ds_tram_json': ds_tram_json   
    }
    return render(request, 'stations/index.html', context)

# 2. VIEW ĐĂNG KÝ (Đã sửa lại để dùng Form mặc định)
def dang_ky(request):
    if request.method == 'POST':
        # Sửa DangKyForm -> UserCreationForm
        form = UserCreationForm(request.POST) 
        if form.is_valid():
            user = form.save()
            login(request, user) 
            return redirect('index')
    else:
        # Sửa DangKyForm -> UserCreationForm
        form = UserCreationForm()
        
    return render(request, 'stations/register.html', {'form': form})

# 3. VIEW CHI TIẾT
def chi_tiet_tram(request, tram_id):
    tram = get_object_or_404(TramXang, pk=tram_id)
    return render(request, 'stations/detail.html', {'tram': tram})
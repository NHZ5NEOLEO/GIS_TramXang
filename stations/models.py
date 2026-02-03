from django.db import models

class TramXang(models.Model):
    # --- THÔNG TIN CƠ BẢN ---
    ten_tram = models.CharField(max_length=200, verbose_name="Tên Trạm")
    dia_chi = models.CharField(max_length=500, verbose_name="Địa chỉ")
    
    # --- DỮ LIỆU BẢN ĐỒ (GIS) ---
    vi_do = models.FloatField(verbose_name="Vĩ độ (Latitude)")
    kinh_do = models.FloatField(verbose_name="Kinh độ (Longitude)")
    
    # --- HÌNH ẢNH & THỜI GIAN ---
    # upload_to='tram_imgs/' -> Ảnh sẽ lưu vào media/tram_imgs/
    hinh_anh = models.ImageField(upload_to='tram_imgs/', blank=True, null=True, verbose_name="Hình ảnh trạm")
    gio_mo_cua = models.CharField(max_length=50, default="24/24", verbose_name="Giờ mở cửa")
    
    # --- CÁC LOẠI XĂNG (Tiện ích) ---
    co_ban_ron95 = models.BooleanField(default=True, verbose_name="Bán RON 95")
    co_ban_e5 = models.BooleanField(default=True, verbose_name="Bán E5")
    co_ban_dau = models.BooleanField(default=True, verbose_name="Bán Dầu Diesel")

    # --- QUẢN TRỊ ---
    hoat_dong = models.BooleanField(default=True, verbose_name="Đang hoạt động")
    ngay_cap_nhat = models.DateTimeField(auto_now=True, verbose_name="Cập nhật cuối")

    def __str__(self):
        return self.ten_tram
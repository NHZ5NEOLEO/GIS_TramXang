from django.contrib import admin
from django.utils.html import format_html
from .models import TramXang

class TramXangAdmin(admin.ModelAdmin):
    # 1. CÁC CỘT HIỂN THỊ
    # Mình thêm cột 'hinh_anh_nho' để bạn thấy ảnh trạm ngay bên ngoài
    list_display = ('ten_tram', 'dia_chi', 'hinh_anh_nho', 'toa_do_gps', 'link_map')
    
    # 2. THANH TÌM KIẾM
    search_fields = ('ten_tram', 'dia_chi')
    
    # 3. SỐ LƯỢNG BẢN GHI TRÊN 1 TRANG (Mặc định là 100, chỉnh xuống 20 cho nhẹ)
    list_per_page = 20

    # --- CÁC HÀM TÙY CHỈNH (CUSTOM METHODS) ---

    # A. Hiển thị tọa độ đẹp
    def toa_do_gps(self, obj):
        return f"{obj.vi_do:.4f}, {obj.kinh_do:.4f}" # Cắt bớt số lẻ cho gọn
    toa_do_gps.short_description = "GPS (Vĩ, Kinh)"

    # B. Hiển thị ảnh thu nhỏ (Thumbnail)
    def hinh_anh_nho(self, obj):
        if obj.hinh_anh:
            # Hiển thị ảnh nhỏ kích thước 50px
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 5px;" />', obj.hinh_anh.url)
        return "❌ Không có ảnh"
    hinh_anh_nho.short_description = "Ảnh"

    # C. Nút xem bản đồ (ĐÃ SỬA LINK CHUẨN)
    def link_map(self, obj):
        if obj.vi_do and obj.kinh_do:
            # Link chuẩn để mở Google Maps và ghim kim
            url = f"https://www.google.com/maps?q={obj.vi_do},{obj.kinh_do}"
            
            return format_html(
                '<a href="{}" target="_blank" class="button" style="background-color: #198754; color: white; padding: 5px 10px; border-radius: 5px; text-decoration: none;">'
                '📍 Xem Map</a>',
                url
            )
        return "Chưa có tọa độ"
    link_map.short_description = "Google Maps"

# --- ĐĂNG KÝ MODEL ---
admin.site.register(TramXang, TramXangAdmin)

# --- TÙY CHỈNH GIAO DIỆN CHUNG ---
admin.site.site_header = "HỆ THỐNG QUẢN LÝ TRẠM XĂNG"
admin.site.site_title = "Admin GIS"
admin.site.index_title = "Quản trị dữ liệu bản đồ"
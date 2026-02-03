from django.contrib import admin
from django.urls import path, include
# --- Thêm 2 dòng import này ---
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('stations.urls')),
]

# --- Thêm đoạn này vào cuối file ---
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
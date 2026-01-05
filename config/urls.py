from django.contrib import admin
from django.urls import path, include # <-- Добавь include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')), # <-- Теперь все доступно по /api/
]
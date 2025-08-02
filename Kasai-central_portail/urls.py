# Kasai-central_portail/urls.py
from django.contrib import admin
from django.urls import path, include
from resume import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('resume.urls')),
    path('contact/', views.contact, name='contact'),
    path('success/', views.success, name='success'),

    path('actualites/', include('actualites.urls')),  # ← cette ligne est essentielle
    path('admin/', admin.site.urls),
    path('', include('resume.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
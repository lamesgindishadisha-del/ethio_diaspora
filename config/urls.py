import os
from django.contrib import admin
from django.urls import include, path
from services import views as service_views

admin_path = os.environ.get('DJANGO_ADMIN_PATH', 'admin/').lstrip('/')
if admin_path and not admin_path.endswith('/'):
    admin_path += '/'

urlpatterns = [
    path(admin_path, admin.site.urls),
    path('canary/', service_views.canary, name='canary'),
    path('', include('services.urls')),
]
import os
from django.contrib import admin
from django.urls import include, path

ADMIN_PATH = os.environ.get('DJANGO_ADMIN_PATH', 'vault-ab-94x/')

urlpatterns = [
    path(ADMIN_PATH, admin.site.urls),
    path('', include('services.urls')),
]
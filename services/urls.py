from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/inquiries/', views.submit_inquiry, name='submit_inquiry'),
]
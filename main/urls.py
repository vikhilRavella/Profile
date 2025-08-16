from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.home, name='contact'),  # Placeholder, can be replaced with a real contact view
]

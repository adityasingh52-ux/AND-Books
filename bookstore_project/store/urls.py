from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]
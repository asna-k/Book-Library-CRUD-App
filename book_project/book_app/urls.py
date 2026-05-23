from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_book, name='add'),
    path('edit/<int:pk>/', views.edit_book, name='edit'),
    path('delete/<int:pk>/', views.delete_book, name='delete'),
]
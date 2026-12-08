from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login_view'),
    path('logout/', views.logout_view, name='logout_view'),
    path('add/', views.add_note, name='add'),
    path('delete/', views.delete_note, name='delete'),
    path('validate_pin/<int:note_id>/', views.validate_pin, name='validate_pin')
    ]

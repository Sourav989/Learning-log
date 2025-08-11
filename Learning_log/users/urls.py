from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns= [
    path('users/login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('users/logout/',views.logout_view,name='users/logout'),
    path('users/register/',views.register,name='users/register'),
]

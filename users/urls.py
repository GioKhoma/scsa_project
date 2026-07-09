from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    path("login_user/", views.login_user, name="login_user"),
    path("logout_user/", views.logout_user, name="logout_user"),
    path("register_user/", views.register_user, name="register_user"),

    path("change_password/", views.change_password, name="change_password"),

    path('reset-password/', views.custom_password_reset_request, name='password_reset'),
    path('reset/<uidb64>/<token>/', views.custom_password_reset_confirm, name='custom_password_reset_confirm'),
]
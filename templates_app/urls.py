from django.urls import path
from . import views

app_name = "templates_app"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("posts/", views.posts, name="posts"),
    path("profile_list/", views.profile_list, name="profile_list"),

    path("employee/", views.employee, name="employee"),
    path("contact/", views.contact, name="contact"),

    path("edit_emp/<int:emp_id>/", views.edit_emp, name="edit_emp"),
    path("delete_emp/<int:emp_id>/", views.delete_emp, name="delete_emp"),
]

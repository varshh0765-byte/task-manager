from django.urls import path
from django.contrib.auth import views as auth
from . import views
urlpatterns = [
    path("", views.dashboard, name="home"),
    path("project/<int:pk>/", views.project, name="project"),
    path("task/<int:pk>/", views.task_detail, name="task"),
    path("task/<int:pk>/move/", views.move, name="move"),
    path("register/", views.register, name="register"),
    path("login/", auth.LoginView.as_view(), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
]

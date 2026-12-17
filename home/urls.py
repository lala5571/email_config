
from django.urls import path
from . import views

urlpatterns = [
    path("", views.teacher_login, name="login"),
    path("compose/", views.compose_email, name="compose_email"),
    path("report/", views.email_report, name="email_report"),
]

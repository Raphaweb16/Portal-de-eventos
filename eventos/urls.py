# alunos/urls.py​

from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('adimin/', admin.site.urls),
    path("", views.home, name="home")
]
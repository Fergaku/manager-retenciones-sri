# retenciones/urls.py
from django.urls import path

from . import views

app_name = "retenciones"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("retenciones/", views.RetencionListView.as_view(), name="lista"),
    path("retenciones/<int:pk>/", views.RetencionDetailView.as_view(), name="detalle"),
]
from django.urls import path
from . import views

urlpatterns = [
    path("sessions/", views.SessionListView.as_view(), name="session_list"),
]
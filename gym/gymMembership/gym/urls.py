from django.urls import path
from . import views

urlpatterns = [
    path("sessions/", views.SessionListView.as_view(), name="session_list"),
    path("book/", views.BookingCreateView.as_view(), name="booking_add"),
        path("members/<int:pk>/", views.MemberDetailView.as_view(), name="member_detail"),
]
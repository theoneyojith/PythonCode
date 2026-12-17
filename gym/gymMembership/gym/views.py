from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import Session
from django.urls import reverse_lazy
from .models import Booking


class SessionListView(ListView):
    model = Session
    queryset = (
        Session.objects
        .select_related("trainer")
        .prefetch_related("bookings__member")
        .order_by("start_time")
    )

class BookingCreateView(CreateView):
    model = Booking
    fields = ["member", "session"]
    success_url = reverse_lazy("session_list")
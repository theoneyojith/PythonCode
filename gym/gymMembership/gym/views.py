from django.shortcuts import render
from django.views.generic import ListView
from .models import Session


class SessionListView(ListView):
    model = Session
    queryset = (
        Session.objects
        .select_related("trainer")
        .prefetch_related("bookings__member")
        .order_by("start_time")
    )
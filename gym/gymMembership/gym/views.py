from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import Session
from django.urls import reverse_lazy
from .models import Booking
from rest_framework import viewsets
from .serializers import SessionSerializer
from django.views.generic import DetailView
from .models import Member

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

class SessionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SessionListView.queryset
    serializer_class = SessionSerializer

class MemberDetailView(DetailView):
    model = Member
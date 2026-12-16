from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets

from .models import Book
from .serializers import BookSerializer


class BookListView(ListView):
    model = Book


class BookCreateView(CreateView):
    model = Book
    fields = ["title", "author", "publication", "publish_year"]
    success_url = reverse_lazy("book_list")


class BookUpdateView(UpdateView):
    model = Book
    fields = ["title", "author", "publication", "publish_year"]
    success_url = reverse_lazy("book_list")


class BookDeleteView(DeleteView):
    model = Book
    success_url = reverse_lazy("book_list")


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
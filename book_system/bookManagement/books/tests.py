from django.test import TestCase
from django.urls import reverse

from .models import Book


class BookTests(TestCase):
    def setUp(self):
        # runs before every test
        self.book = Book.objects.create(
            title="Test Book",
            author="Test Author",
            publication="Test House",
            publish_year=2020,
        )

    def test_list_page_shows_book(self):
        response = self.client.get(reverse("book_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Book")

    def test_add_book(self):
        self.client.post(reverse("book_add"), {
            "title": "New Book",
            "author": "Someone",
            "publication": "Some House",
            "publish_year": 2024,
        })
        self.assertEqual(Book.objects.count(), 2)

    def test_delete_book(self):
        self.client.post(reverse("book_delete", args=[self.book.pk]))
        self.assertEqual(Book.objects.count(), 0)

    def test_api_returns_books(self):
        response = self.client.get("/api/books/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Book")
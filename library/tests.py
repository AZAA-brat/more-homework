from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Author, Book
from .serializers import BookSerializer


class BookApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = Author.objects.create(name="Лев Толстой")
        cls.book = Book.objects.create(
            title="Война и мир", author=cls.author, year=1869, pages=1225
        )

    def test_list_nested_author(self):
        response = self.client.get(reverse("book-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()[0]["author"],
            {"id": self.author.pk, "name": "Лев Толстой"},
        )
        self.assertNotIn("author_id", response.json()[0])

    def test_detail_and_404(self):
        response = self.client.get(reverse("book-detail", args=[self.book.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["title"], "Война и мир")

        response = self.client.get(reverse("book-detail", args=[9999]))
        self.assertEqual(response.status_code, 404)

    def test_validate_year(self):
        serializer = BookSerializer(
            data={
                "title": "Будущая книга",
                "author_id": self.author.pk,
                "year": date.today().year + 1,
                "pages": 100,
            }
        )
        self.assertFalse(serializer.is_valid())
        self.assertIn("year", serializer.errors)

    def test_validate_pages(self):
        serializer = BookSerializer(
            data={
                "title": "Книга без страниц",
                "author_id": self.author.pk,
                "year": 2000,
                "pages": 0,
            }
        )
        self.assertFalse(serializer.is_valid())
        self.assertIn("pages", serializer.errors)

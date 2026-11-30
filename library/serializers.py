from datetime import date

from rest_framework import serializers

from .models import Author, Book


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ("id", "name")


class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(), source="author", write_only=True
    )

    class Meta:
        model = Book
        fields = ("id", "title", "author", "author_id", "year", "pages")

    def validate_year(self, value):
        if value > date.today().year:
            raise serializers.ValidationError(
                f"Год издания не может быть больше текущего ({date.today().year})."
            )
        return value

    def validate_pages(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Количество страниц должно быть больше 0."
            )
        return value



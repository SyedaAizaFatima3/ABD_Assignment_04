
from .models import Author
from django.db.models import Count


def display_author_books(author_id):
    try:
        author = Author.objects.get(pk=author_id)

        print("Name:", author.name)
        print("Birth Date:", author.birth_date)
        print("Country:", author.country)

        print("Books:")
        for book in author.books.all():
            print(book.title)

    except Author.DoesNotExist:
        print("Author not found.")


def display_authors_book_count():
    authors = Author.objects.annotate(total_books=Count("books"))

    for author in authors:
        print(author.name, "-", author.total_books, "books")

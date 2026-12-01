
from .models import Book

def add_sample_books():
    books = [
        Book(title="Python Basics", author="John Smith",
             published_date="2022-01-10", isbn="1111111111"),
        Book(title="Django Web Development", author="Jane Doe",
             published_date="2023-05-15", isbn="2222222222"),
        Book(title="Database Systems", author="Ali Khan",
             published_date="2021-09-20", isbn="3333333333"),
    ]

    Book.objects.bulk_create(books)
    print("Sample books added!")

def display_books():
    for book in Book.objects.all():
        print(book.id, book.title, book.author,
              book.published_date, book.isbn)

def display_book_by_id(book_id):
    try:
        book = Book.objects.get(pk=book_id)
        print(book.id, book.title, book.author,
              book.published_date, book.isbn)
    except Book.DoesNotExist:
        print("Book not found.")

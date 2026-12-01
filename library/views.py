
from django.http import HttpResponse
from .models import Book


def display_books(request):
    books = Book.objects.all()

    output = "<h1>All Books</h1>"

    for book in books:
        output += f"""
        <h3>{book.title}</h3>
        <p>Author: {book.author}</p>
        <p>Published: {book.published_date}</p>
        <p>ISBN: {book.isbn}</p>
        <hr>
        """

    return HttpResponse(output)


def display_book_by_id(request, book_id):
    try:
        book = Book.objects.get(pk=book_id)

        output = f"""
        <h1>Book Details</h1>
        <h3>{book.title}</h3>
        <p>Author: {book.author}</p>
        <p>Published: {book.published_date}</p>
        <p>ISBN: {book.isbn}</p>
        """

        return HttpResponse(output)

    except Book.DoesNotExist:
        return HttpResponse("Book not found")

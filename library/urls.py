from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.display_books, name='display_books'),
    path('books/<int:book_id>/', views.display_book_by_id, name='display_book_by_id'),
]
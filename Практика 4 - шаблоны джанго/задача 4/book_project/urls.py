from django.urls import path

from books.views import book_detail


urlpatterns = [
    path('', book_detail),
]

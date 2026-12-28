from decimal import Decimal

from django.shortcuts import render


def book_detail(request):
    """Отображает информацию о книге."""
    book = {
        'title': 'Капитанская дочка',
        'author': 'А. С. Пушкин',
        'year': 1836,
        'description': 'Исторический роман о чести, любви и выборе.',
        'price': Decimal('1250.50'),
    }

    return render(request, 'books/book.html', {'book': book})

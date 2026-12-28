from decimal import Decimal

from django.shortcuts import render


def book_list(request):
    """Отображает список книг."""
    books = [
        {
            'title': 'Капитанская дочка',
            'author': 'А. С. Пушкин',
            'price': Decimal('1250.50'),
        },
        {
            'title': 'Герой нашего времени',
            'author': 'М. Ю. Лермонтов',
            'price': Decimal('850'),
        },
        {
            'title': 'Мёртвые души',
            'author': 'Н. В. Гоголь',
            'price': Decimal('990'),
        },
    ]

    return render(request, 'books/book_list.html', {'books': books})

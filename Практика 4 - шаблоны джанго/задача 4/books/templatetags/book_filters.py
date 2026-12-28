from decimal import Decimal, InvalidOperation

from django import template


register = template.Library()


@register.filter
def format_price(value):
    """Форматирует цену с двумя знаками после запятой и знаком рубля."""
    try:
        price = Decimal(str(value))

        if not price.is_finite():
            return 'Цена не указана'
    except (InvalidOperation, ValueError, TypeError):
        return 'Цена не указана'

    return f'{price:,.2f}'.replace(',', ' ').replace('.', ',') + ' ₽'

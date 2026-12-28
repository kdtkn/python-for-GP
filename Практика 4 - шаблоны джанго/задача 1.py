import requests


def show_pokemon_list():
    """Выводит список первых 20 покемонов."""
    url = 'https://pokeapi.co/api/v2/pokemon/?limit=20'
    response = requests.get(url)
    data = response.json()

    print('Список покемонов:')

    for pokemon in data['results']:
        print(pokemon['name'])


def show_pokemon_info(name):
    """Выводит информацию о выбранном покемоне.

    name — название покемона.
    """
    url = 'https://pokeapi.co/api/v2/pokemon/' + name
    response = requests.get(url)

    if response.status_code != 200:
        print('Покемон не найден.')
        return

    data = response.json()

    print('Имя:', data['name'])
    print('Вес:', data['weight'] / 10, 'кг')
    print('Рост:', data['height'] / 10, 'м')

    print('Типы:')
    for pokemon_type in data['types']:
        print(pokemon_type['type']['name'])

    print('Способности:')
    for ability in data['abilities']:
        print(ability['ability']['name'])


show_pokemon_list()

name = input('Имя покемона: ').lower().strip()
show_pokemon_info(name)

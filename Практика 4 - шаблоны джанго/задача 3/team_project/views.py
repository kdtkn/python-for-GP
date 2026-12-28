import requests
from django.shortcuts import render


def get_pokemon(name):
    """Получает характеристики покемона по его имени."""
    url = 'https://pokeapi.co/api/v2/pokemon/' + name
    response = requests.get(url, timeout=10)

    if response.status_code == 404:
        return None

    response.raise_for_status()
    data = response.json()

    types = []
    abilities = []
    stats = {}

    for item in data['types']:
        types.append(item['type']['name'])

    for item in data['abilities']:
        abilities.append(item['ability']['name'])

    for item in data['stats']:
        stats[item['stat']['name']] = item['base_stat']

    return {
        'name': data['name'],
        'types': types,
        'abilities': abilities,
        'weight': data['weight'] / 10,
        'height': data['height'] / 10,
        'stats': stats,
    }


def training_battle(first, second):
    """Определяет победителя упрощённого тренировочного боя."""
    if second['stats']['speed'] > first['stats']['speed']:
        first, second = second, first

    hp1 = first['stats']['hp']
    hp2 = second['stats']['hp']

    damage1 = max(1, first['stats']['attack'] - second['stats']['defense'])
    damage2 = max(1, second['stats']['attack'] - first['stats']['defense'])

    rounds = 0

    while hp1 > 0 and hp2 > 0:
        rounds += 1
        hp2 -= damage1

        if hp2 > 0:
            hp1 -= damage2

    if hp1 > 0:
        winner = first['name']
    else:
        winner = second['name']

    return winner, rounds


def index(request):
    """Обрабатывает действия пользователя и выводит его команду."""
    team = request.session.get('team', {})
    message = ''
    found = None

    if request.method == 'POST':
        action = request.POST.get('action')
        name = request.POST.get('name', '').strip().lower()

        if action in ('add', 'search'):
            if not name:
                message = 'Введите имя покемона.'
            elif not name.replace('-', '').isalnum():
                message = 'Введите имя без пробелов и специальных знаков.'
            elif action == 'add' and name in team:
                message = 'Этот покемон уже в команде.'
            else:
                try:
                    pokemon = get_pokemon(name)

                    if pokemon is None:
                        message = 'Покемон не найден.'
                    elif action == 'search':
                        found = pokemon
                    elif pokemon['name'] in team:
                        message = 'Этот покемон уже в команде.'
                    else:
                        team[pokemon['name']] = pokemon
                        message = 'Покемон добавлен в команду.'
                except requests.RequestException:
                    message = 'Не удалось получить данные из PokéAPI.'

        elif action == 'remove':
            if name in team:
                del team[name]
                message = 'Покемон удалён из команды.'
            else:
                message = 'Такого покемона нет в команде.'

        elif action == 'battle':
            first = request.POST.get('first')
            second = request.POST.get('second')

            if first == second or first not in team or second not in team:
                message = 'Выберите двух разных покемонов из команды.'
            else:
                winner, rounds = training_battle(team[first], team[second])
                message = f'Победитель: {winner}. Раундов: {rounds}.'

        request.session['team'] = team

    return render(request, 'index.html', {
        'team': team,
        'found': found,
        'message': message,
    })

import requests
from django.shortcuts import render


def get_breeds():
    """Возвращает список пород и разновидностей собак."""
    url = 'https://dog.ceo/api/breeds/list/all'
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    breeds = []

    for breed in data['message']:
        breeds.append(breed)

        for sub_breed in data['message'][breed]:
            breeds.append(breed + '/' + sub_breed)

    return breeds


def get_dog_image(breed):
    """Возвращает ссылку на случайное фото собаки указанной породы."""
    url = 'https://dog.ceo/api/breed/' + breed + '/images/random'
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()['message']


def index(request):
    """Выводит список пород и фотографии выбранных собак."""
    breeds = []
    images = []
    errors = []

    selected = request.GET.get('breeds', '').strip()

    try:
        breeds = get_breeds()
    except requests.RequestException:
        errors.append('Не удалось получить список пород.')

    if selected and breeds:
        for name in selected.split(','):
            breed = name.strip().lower()

            if not breed:
                continue

            if breed not in breeds:
                errors.append('Порода не найдена: ' + breed)
                continue

            try:
                image = get_dog_image(breed)
                images.append({'breed': breed, 'url': image})
            except requests.RequestException:
                errors.append('Не удалось получить фото: ' + breed)

    return render(request, 'index.html', {
        'breeds': breeds,
        'images': images,
        'errors': errors,
        'selected': selected,
    })

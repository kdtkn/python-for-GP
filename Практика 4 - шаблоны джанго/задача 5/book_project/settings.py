import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'local-development-only')
DEBUG = True
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

ROOT_URLCONF = 'book_project.urls'

INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'books',
]

MIDDLEWARE = []

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {},
    },
]

STATIC_URL = '/static/'
LANGUAGE_CODE = 'ru-ru'

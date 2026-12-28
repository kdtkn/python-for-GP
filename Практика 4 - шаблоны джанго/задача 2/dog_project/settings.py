import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'local-development-only')
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

ROOT_URLCONF = 'dog_project.urls'

INSTALLED_APPS = []
MIDDLEWARE = []

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {},
    },
]

LANGUAGE_CODE = 'ru-ru'

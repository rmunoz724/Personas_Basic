import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
# Solo para laboratorio local. Configurar una clave secreta propia fuera de desarrollo.
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'solo-laboratorio-local-no-produccion')
DEBUG = True
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']
ROOT_URLCONF = 'app.urls'
INSTALLED_APPS = ['app']
MIDDLEWARE = ['django.middleware.security.SecurityMiddleware',
              'django.middleware.common.CommonMiddleware',
              'django.middleware.csrf.CsrfViewMiddleware']
DATABASES = {}
TEMPLATES = [{'BACKEND': 'django.template.backends.django.DjangoTemplates',
              'APP_DIRS': True, 'OPTIONS': {}}]
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_TZ = True
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

WSGI_APPLICATION = 'app.wsgi.application'

API_URL = os.environ.get('API_URL', 'http://127.0.0.1:8000').rstrip('/')
API_USER = os.environ.get('API_USER', '')
API_PASSWORD = os.environ.get('API_PASSWORD', '')

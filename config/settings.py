"""Local settings for the independent CrossNest Django project."""
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get('CROSSNEST_SECRET_KEY', 'crossnest-local-development-not-for-production')
DEBUG = os.environ.get('CROSSNEST_DEBUG', '1') == '1'
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '[::1]', 'testserver']
ROOT_URLCONF = 'config.urls'
INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'django_distill',
    'crossnest',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.common.CommonMiddleware',
]
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': ['django.template.context_processors.request']},
}]
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Bangkok'
USE_TZ = True

# These are intentionally blank until both repositories/websites actually exist.
# Set them later to display live links in About, header, and footer.
CROSSNEST_SOURCE_URL = os.environ.get('CROSSNEST_SOURCE_URL', '')
CROSSNEST_WEBSITE_URL = os.environ.get('CROSSNEST_WEBSITE_URL', '')
CROSSNEST_AUTHOR_URL = 'https://sunthud.com/'

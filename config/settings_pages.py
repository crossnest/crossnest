"""Settings for static export to an ORGANIZATION GitHub Pages root site."""
from .settings import *
DEBUG = False
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'testserver', 'crossnest.github.io']
# Organization websites live at https://crossnest.github.io/, NOT /crossnest/.
STATIC_URL = '/static/'

"""All CrossNest pages are at the website root, not under /crossnest/."""
from django.urls import include, path
urlpatterns = [path('', include('crossnest.urls'))]

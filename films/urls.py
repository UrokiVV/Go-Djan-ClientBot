# films\urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('films01', views.films01, name='films01'),    # test: films/films01
    path('test_api_command', views.test_api_command, name='test_api_command'),  # test_api_command
]

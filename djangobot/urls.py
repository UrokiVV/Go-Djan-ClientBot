"""
URL configuration for djangobot project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from bot.views import register_user
from bot.views import get_user_info, get_all_users, get_all_users_sorted
from bot.views import test

urlpatterns = [
    path('admin/', admin.site.urls),
    # API endpoints
    path('api/register/', register_user),
    path('api/myinfo/<str:nickname>/', get_user_info, name='get_user_info'),
    path('api/all_users/', get_all_users, name='get_all_users'),
    path('api/all_users_sort/', get_all_users_sorted, name='get_all_users_sorted'),
    # test
    path('api/test/', test),
    path('films/', include('films.urls')),
]

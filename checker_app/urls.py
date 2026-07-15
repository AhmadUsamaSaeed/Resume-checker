from django.urls import path
from .views import *

app_name = 'checker_app'
urlpatterns = [
    path('', home, name='home'),
]


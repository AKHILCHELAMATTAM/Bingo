from django.urls import path
from .views import bingo_game

urlpatterns = [
    path('', bingo_game, name='bingo'),
]

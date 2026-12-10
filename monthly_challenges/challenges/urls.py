from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('<int:month>', views.challenges_by_number),
    path('<str:month>', views.challenges, name='month-challenge'),
]

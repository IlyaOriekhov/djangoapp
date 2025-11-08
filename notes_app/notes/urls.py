from django.urls import path

import notes
from .views import congrats, notes_list

urlpatterns = [
    path('congrats/', congrats),
    path('notes/', notes_list, name='notes_list'),
]
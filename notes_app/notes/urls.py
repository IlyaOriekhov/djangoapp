from django.urls import path
from .views import congrats

urlpatterns = [
    path('congrats/', congrats)
]
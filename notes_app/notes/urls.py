from django.urls import path
from .views import note_list, category_detail

urlpatterns = [
    path('notes/', note_list, name='note_list'),
    path('category/<int:category_id>/', category_detail, name='category_detail'),
]

from django.shortcuts import render
from .models import Note, Category


def note_list(request):
    notes = Note.objects.all()
    return render(request, 'note_list.html', {'notes': notes})


def category_detail(request, category_id):
    category = Category.objects.get(id=category_id)
    notes = category.notes.all()
    return render(request, 'category_detail.html', {
        'category': category,
        'notes': notes,
    })

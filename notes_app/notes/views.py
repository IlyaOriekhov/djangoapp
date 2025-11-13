from django.urls import reverse_lazy
from django.utils.timezone import now
from datetime import timedelta

from django.views.generic import CreateView, DetailView, UpdateView, DeleteView, ListView

from .models import Note
from .forms import NoteForm

class NoteCreateView(CreateView):
    model = Note
    form_class = NoteForm
    template_name = "note_form.html"
    success_url = reverse_lazy("note_list")

class NoteDetailView(DetailView):
    model = Note
    template_name = "note_detail.html"

class NoteUpdateView(UpdateView):
    model = Note
    form_class = NoteForm
    template_name = "note_form.html"
    success_url = reverse_lazy("note_list")

class NoteDeleteView(DeleteView):
    model = Note
    template_name = "note_confirm_delete.html"
    success_url = reverse_lazy("note_list")

class NoteListView(ListView):
    model = Note
    template_name = "note_list.html"
    context_object_name = "notes"

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.GET.get('category')
        reminder = self.request.GET.get('reminder')
        search = self.request.GET.get('search')

        if category:
            queryset = queryset.filter(category__title__icontains=category)

        if reminder:
            queryset = queryset.filter(reminder__lte=reminder)

        if search:
            queryset = queryset.filter(title__icontains=search)

        return queryset


from django.shortcuts import render, redirect
from django.urls import reverse_lazy

from django.views.generic import CreateView, DetailView, UpdateView, DeleteView, ListView
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Note, NoteGroup
from .forms import NoteForm, LoginForm, RegisterForm


class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Note
    form_class = NoteForm
    template_name = "note_form.html"
    success_url = reverse_lazy("note_list")

    def form_valid(self, form):
        form.instance.user = self.request.user

        group_id = self.request.GET.get('group')
        if group_id:
            try:
                group = NoteGroup.objects.get(id=group_id)
                if self.request.user in group.members.all():
                    form.instance.group = group
            except NoteGroup.DoesNotExist:
                pass

        return super().form_valid(form)

class NoteDetailView(DetailView):
    model = Note
    template_name = "note_detail.html"
    context_object_name = 'note'

    def get_queryset(self):
        queryset = super().get_queryset()

        if not self.request.user.is_authenticated:
            return queryset


        user = self.request.user
        user_groups = user.note_groups.all()
        return (queryset.filter(user=user) |
                queryset.filter(group__in=user_groups) |
                queryset.exclude(user=user))


class NoteUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Note
    form_class = NoteForm
    template_name = "note_form.html"
    success_url = reverse_lazy("note_list")

    def test_func(self):
        note = self.get_object()
        return note.user == self.request.user


class NoteDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Note
    template_name = "note_confirm_delete.html"
    success_url = reverse_lazy("note_list")

    def test_func(self):
        note = self.get_object()
        return note.user == self.request.user


class NoteListView(ListView):
    model = Note
    template_name = "note_list.html"
    context_object_name = "notes"

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.is_authenticated:
            user = self.request.user
            view_mode = self.request.GET.get('view_mode', 'all')

            if view_mode == 'personal':
                queryset = queryset.filter(user=user, group__isnull=True)
            elif view_mode == 'group':
                user_groups = user.note_groups.all()
                queryset = queryset.filter(group__in=user_groups)
            elif view_mode == 'my':
                user_groups = user.note_groups.all()
                queryset = queryset.filter(user=user) | queryset.filter(group__in=user_groups)

        category = self.request.GET.get('category')
        reminder = self.request.GET.get('reminder')
        search = self.request.GET.get('search')

        if category:
            queryset = queryset.filter(category__title__icontains=category)
        if reminder:
            queryset = queryset.filter(reminder__lte=reminder)
        if search:
            queryset = queryset.filter(title__icontains=search)

        return queryset.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['view_mode'] = self.request.GET.get('view_mode', 'all')
        if self.request.user.is_authenticated:
            context['user_groups'] = self.request.user.note_groups.all()
        return context


def login_view(request):
    if request.method == "GET":
        form = LoginForm()
        return render(request, 'login.html', {"form": form})

    elif request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, f"Congrats, {username}!")
                return redirect('note_list')
            else:
                messages.error(request, "Incorrect username or password")

        return render(request, 'login.html', {"form": form})


def register_view(request):
    if request.method == "GET":
        form = RegisterForm()
        return render(request, 'register.html', {"form": form})

    elif request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration succesfull!")
            return redirect('note_list')

        return render(request, 'register.html', {"form": form})


def logout_view(request):
    logout(request)
    messages.success(request, "You successfully log out!")
    return redirect('note_list')

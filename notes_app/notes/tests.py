import pytest
import factory
from django.urls import reverse
from datetime import date

from .models import Note, Category, NoteGroup
from .forms import NoteForm


class CategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Category

    title = factory.Faker("sentence", nb_words=3)

class NoteGroupFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = NoteGroup

    name = factory.Faker("name")

class NoteFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Note

    title = factory.Faker("sentence", nb_words=4)
    text = factory.Faker("text")
    category = factory.SubFactory(CategoryFactory)


@pytest.fixture
def category():
    return CategoryFactory()


@pytest.fixture
def note(category, django_user_model):
    user = django_user_model.objects.create_user(username="test", password="12345")
    return Note.objects.create(
        title="Some note",
        text="And text for note",
        user=user,
        category=category,
        reminder=None
    )

@pytest.mark.django_db
def test_note_factory(django_user_model):
    user = django_user_model.objects.create_user(username="a", password="b")
    note = NoteFactory(user=user)
    assert note.id is not None
    assert isinstance(note.title, str)
    assert isinstance(note.text, str)
    assert note.user == user


@pytest.mark.django_db
def test_category_factory():
    cat = CategoryFactory()
    assert cat.id is not None
    assert isinstance(cat.title, str)


@pytest.mark.django_db
def test_note_creation(django_user_model, category):
    user = django_user_model.objects.create_user(username="test", password="12345")

    note = Note.objects.create(
        title="My another note",
        text="Hello",
        user=user,
        category=category,
        reminder=None
    )

    assert note.id is not None
    assert str(note) == "My another note"

@pytest.mark.django_db
def test_note_form_valid(category):
    form_data = {
        "title": "Example note test",
        "text": "Text for form",
        "reminder": "",
        "category": category.id
    }
    form = NoteForm(data=form_data)
    assert form.is_valid()


@pytest.mark.django_db
def test_note_form_invalid(category):
    form_data = {
        "title": "",
        "text": "Aggaain text",
        "reminder": "",
        "category": category.id
    }
    form = NoteForm(data=form_data)

    assert not form.is_valid()
    assert "title" in form.errors
    assert form.errors["title"] == ["This field is required."]




@pytest.mark.django_db
def test_note_list_view(client, django_user_model):
    NoteFactory.create_batch(3)

    url = reverse("note_list")
    response = client.get(url)

    assert response.status_code == 200
    assert len(response.context["notes"]) == 3

@pytest.mark.django_db
def test_note_create_view(client, django_user_model, category):
    user = django_user_model.objects.create_user(username="test", password="12345")
    client.force_login(user)

    url = reverse("note_create")
    data = {
        "title": "My new note",
        "text": "And text for note",
        "reminder": "",
        "category": category.id
    }

    response = client.post(url, data)

    assert response.status_code == 302

    note = Note.objects.get(title="My new note")
    assert note.title == "My new note"
    assert note.text == "And text for note"
    assert note.category == category
    assert note.user == user
#
@pytest.mark.django_db
def test_note_update_view(client, note, category):
    client.force_login(note.user)

    url = reverse("note_edit", args=[note.id])
    updated_data = {
        "title": "Updated title",
        "text": "Updated text for this note",
        "category": category.id,
        "reminder": date(2025, 12, 31),
    }

    response = client.post(url, updated_data)
    assert response.status_code == 302

    note.refresh_from_db()
    assert note.title == "Updated title"
    assert note.text == "Updated text for this note"

@pytest.mark.django_db
def test_note_delete_view(client, note):
    client.force_login(note.user)

    url = reverse("note_delete", args=[note.id])
    response = client.post(url)

    assert response.status_code == 302

    with pytest.raises(Note.DoesNotExist):
        Note.objects.get(id=note.id)

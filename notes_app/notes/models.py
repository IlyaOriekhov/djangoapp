from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title}"

    class Meta:
        ordering = ['title']

class NoteGroup(models.Model):
    name = models.CharField(max_length=100)
    members = models.ManyToManyField(User, related_name='note_groups')

    def __str__(self):
        return self.name


class Note(models.Model):
    title = models.CharField(max_length=150)
    text = models.TextField()
    reminder = models.DateTimeField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='notes')

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes', null=True)
    group = models.ForeignKey(NoteGroup, on_delete=models.CASCADE, related_name='notes', null=True, blank=True)

    def __str__(self):
        return f"{self.title}"

    class Meta:
        ordering = ['-id']

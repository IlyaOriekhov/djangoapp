from django.contrib import admin
from .models import Note, Category, NoteGroup

# Register your models here.
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'category', 'reminder', 'group')
    list_filter = ('category', 'user', 'group')
    search_fields = ('title', 'text', 'user__username')
    # date_hierarchy = 'reminder'

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)


class NoteGroupAdmin(admin.ModelAdmin):
    list_display = ('name',)
    filter_horizontal = ('members',)

admin.site.register(Note, NoteAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(NoteGroup, NoteGroupAdmin)

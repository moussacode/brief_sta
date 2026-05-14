from django.contrib import admin

from notes.models import Categorie, Entry

# Register your models here.

class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nom', 'description', 'color')
    search_fields = ('nom', 'description')
admin.site.register(Categorie, CategorieAdmin)
class EntryAdmin(admin.ModelAdmin):
    list_display = ('titre', 'user', 'date_creation', 'date_modification', 'categorie')
    list_filter = ('date_creation', 'categorie')
    search_fields = ('titre', 'contenu')

admin.site.register(Entry, EntryAdmin)
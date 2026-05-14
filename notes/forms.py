
from django import forms


from notes.models import Entry, Categorie


class NoteForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['titre', 'contenu', 'image', 'categorie']

        widgets = {

            'titre': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-300',
                'placeholder': 'Titre de la note'
            }),

            'contenu': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-300',
                'placeholder': 'Contenu de la note',
                'rows': 5
            }),

            'image': forms.FileInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-300'
            }),

            'categorie': forms.Select(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-300'
            }),
        }
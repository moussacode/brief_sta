from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, CreateView, UpdateView,DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views import View
from django.contrib.auth.forms import UserCreationForm
from .models import Categorie, Entry
from .forms import NoteForm
from .utils import process_image
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
import os

class AnalyzeImageView(LoginRequiredMixin, View):

    def post(self, request, pk):

        note = get_object_or_404(Entry, pk=pk)

        if not note.image:
            return redirect('note_detail', pk=note.pk)
        
        categorie = note.categorie if note.categorie else "Aucune catégorie"
        result, text = process_image(note.image.path, categorie, note.contenu)

        print("Text extracted:", text)
        print("Result from Ollama:", result)

        note.ai_result = result
        note.save()


        return redirect('note_detail', pk=note.pk)

# Create your views here.


class InscriptionView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

class NoteListView(LoginRequiredMixin, ListView):
    paginate_by = 3
    model = Entry
    template_name = 'liste_notes.html'
    context_object_name = 'notes'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = "Toutes les Notes"
        return context

    
    
class NoteDetailView(LoginRequiredMixin, DetailView):
    
    model = Entry
    template_name = 'detail_note.html'
    context_object_name = 'note'


    
class MesNotesView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = 'liste_notes.html'
    context_object_name = 'notes'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = "Mes Notes"
        return context

    def get_queryset(self):
        return Entry.objects.filter(user=self.request.user)

class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Entry
    form_class = NoteForm
    template_name = 'create_note.html'
    success_url = reverse_lazy('mes_notes')
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
class NoteUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Entry
    form_class = NoteForm
    template_name = 'update_note.html'
    
    def get_success_url(self):
        return reverse_lazy('note_detail', kwargs={'pk': self.object.pk})
    def test_func(self):
        note = self.get_object()
        return self.request.user == note.user

class NoteDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Entry
    template_name = 'delete_note.html'
    
    def get_success_url(self):
        return reverse_lazy('mes_notes') 
    def test_func(self):
        note = self.get_object()
        return self.request.user == note.user
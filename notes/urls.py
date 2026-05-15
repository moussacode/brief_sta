from django.urls import path
from .views import  MesNotesView, NoteCreateView, NoteDeleteView, NoteDetailView, NoteListView, NoteUpdateView, AnalyzeImageView

urlpatterns = [
   
    path('toutes-les-notes/', NoteListView.as_view(), name='note_list'),
    path('mes-notes/', MesNotesView.as_view(), name='mes_notes'),
    path('<int:pk>/', NoteDetailView.as_view(), name='note_detail'),
    path('creer/', NoteCreateView.as_view(), name='note_create'),
    path('<int:pk>/modifier/', NoteUpdateView.as_view(), name='note_update'),
    path('<int:pk>/supprimer/', NoteDeleteView.as_view(), name='note_delete'),
    path('analyse-ia/<int:pk>/', AnalyzeImageView.as_view(), name='analyze_image'),
]
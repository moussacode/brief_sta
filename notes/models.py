from django.db import models
from django.contrib.auth.models import User

from colorfield.fields import ColorField
# Create your models here.


class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    prompt_template = models.TextField(blank=True)
    color = ColorField(default="#479764")

    def __str__(self):
        return self.nom

class Entry(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date_modification = models.DateTimeField(auto_now=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name='notes')
    ai_result = models.TextField(null=True, blank=True)
    

    def __str__(self):
        return self.titre

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Entry

@receiver(post_save, sender=Entry)
def notification_entry(sender, instance, created, **kwargs):

    if created:
        titre = instance.titre
        user = instance.user
        categorie = instance.categorie
        return print(f"Nouvelle notification : {user} a créé une nouvelle note intitulée '{titre}' dans la catégorie '{categorie.nom}'.")

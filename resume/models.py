from django.db import models

class MessageContact(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    sujet = models.CharField(max_length=200)
    message = models.TextField()
    date_envoye = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.nom} - {self.sujet}"


class ImageGalerie(models.Model):
    titre = models.CharField(max_length=100)
    image = models.ImageField(upload_to='galerie/')
    date_ajout = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.titre
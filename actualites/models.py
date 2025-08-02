from django.db import models

class Actualite(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    date_pub = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='actualites/', blank=True, null=True)

    def _str_(self):
        return self.titre
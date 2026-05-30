from django.db import models
from django.conf import settings

class Publication(models.Model):
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='publications')
    contenu = models.TextField()
    image = models.ImageField(upload_to='publications/', blank=True, null=True)
    likes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='likes_publications', blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_creation']

    @property
    def total_likes(self):
        return self.likes.count()

    @property
    def total_commentaires(self):
        return self.commentaires.count()

    def __str__(self):
        return f"Publication de {self.auteur.username} ({self.date_creation.strftime('%d/%m/%Y %H:%M')})"


class Commentaire(models.Model):
    publication = models.ForeignKey(Publication, on_delete=models.CASCADE, related_name='commentaires')
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='commentaires_laisses')
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date_creation']

    def __str__(self):
        return f"Commentaire de {self.auteur.username} sur Publication #{self.publication.id}"

from django.urls import path
from . import views

urlpatterns = [
    path('', views.fil_actualite, name='fil_actualite'),
    path('pub/<int:pk>/like/', views.liker_publication, name='liker_publication'),
    path('pub/<int:pk>/commentaire/', views.ajouter_commentaire, name='ajouter_commentaire'),
]

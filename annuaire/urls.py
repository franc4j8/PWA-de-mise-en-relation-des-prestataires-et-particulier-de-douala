from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('inscription/', views.inscription, name='inscription'),
    path('connexion/', views.connexion, name='connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('recherche/', views.recherche, name='recherche'),
    path('prestataire/<int:pk>/', views.detail_prestataire, name='detail_prestataire'),
    path('prestataire/ajouter/', views.ajouter_prestataire, name='ajouter_prestataire'),
    path('prestataire/<int:pk>/modifier/', views.modifier_prestataire, name='modifier_prestataire'),
    path('prestataire/<int:pk>/recommander/', views.ajouter_recommandation, name='ajouter_recommandation'),
]

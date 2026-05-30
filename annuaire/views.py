import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.conf import settings
from .models import Profil, Prestataire, Recommandation, METIERS, QUARTIERS_DOUALA
from .forms import InscriptionForm, ConnexionForm, PrestataireForm, RecommandationForm
from messagerie.models import Message

def inscription(request):
    if request.user.is_authenticated:
        return redirect('accueil')
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Bienvenue, {user.username} ! Votre compte a été créé avec succès.")
            if user.role == 'PRESTATAIRE':
                return redirect('ajouter_prestataire')
            return redirect('accueil')
        else:
            messages.error(request, "Erreur dans les champs du formulaire. Veuillez réessayer.")
    else:
        form = InscriptionForm()
    return render(request, 'annuaire/inscription.html', {'form': form})


def connexion(request):
    if request.user.is_authenticated:
        return redirect('accueil')
    if request.method == 'POST':
        form = ConnexionForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Ravi de vous revoir, {user.username} !")
                return redirect('accueil')
            else:
                messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
    else:
        form = ConnexionForm()
    return render(request, 'annuaire/connexion.html', {'form': form})


def deconnexion(request):
    logout(request)
    messages.info(request, "Vous avez été déconnecté avec succès.")
    return redirect('connexion')


@login_required
def accueil(request):
    # Statistiques pour le dashboard
    total_prestataires = Prestataire.objects.filter(is_valide=True).count()
    total_habitants = Profil.objects.filter(role='HABITANT').count()
    total_recommandations = Recommandation.objects.count()
    
    # Prestataires les mieux notés
    prestataires_stars = sorted(
        Prestataire.objects.filter(is_valide=True),
        key=lambda p: p.note_moyenne,
        reverse=True
    )[:4]
    
    # Derniers prestataires validés inscrits
    derniers_prestataires = Prestataire.objects.filter(is_valide=True).order_by('-date_creation')[:3]
    
    # Messages non lus pour l'utilisateur connecté
    non_lus = Message.objects.filter(destinataire=request.user, lu=False).count()
    
    context = {
        'total_prestataires': total_prestataires,
        'total_habitants': total_habitants,
        'total_recommandations': total_recommandations,
        'prestataires_stars': prestataires_stars,
        'derniers_prestataires': derniers_prestataires,
        'non_lus': non_lus,
    }
    return render(request, 'annuaire/accueil.html', context)


@login_required
def recherche(request):
    query_metier = request.GET.get('metier', '')
    query_quartier = request.GET.get('quartier', '')
    query_nom = request.GET.get('nom', '')
    
    prestataires = Prestataire.objects.filter(is_valide=True)
    afficher_tous = not prestataires.exists()
    if afficher_tous:
        prestataires = Prestataire.objects.all()
    
    if query_metier:
        prestataires = prestataires.filter(metier=query_metier)
    if query_quartier:
        prestataires = prestataires.filter(quartier=query_quartier)
    if query_nom:
        prestataires = prestataires.filter(nom_professionnel__icontains=query_nom)
        
    prestataires = prestataires.order_by('-date_creation')
    
    # Pagination : 6 prestataires par page
    paginator = Paginator(prestataires, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'metiers': METIERS,
        'quartiers': QUARTIERS_DOUALA,
        'selected_metier': query_metier,
        'selected_quartier': query_quartier,
        'selected_nom': query_nom,
        'show_unvalidated_notice': afficher_tous,
    }
    return render(request, 'annuaire/recherche.html', context)


@login_required
def detail_prestataire(request, pk):
    prestataire = get_object_or_404(Prestataire, pk=pk)
    avis = prestataire.recommandations.all().order_by('-date_creation')
    deja_recommande = Recommandation.objects.filter(prestataire=prestataire, auteur=request.user).exists()
    
    # Empêcher le prestataire de s'auto-recommander ou de s'auto-évaluer
    peut_recommander = (request.user.role == 'HABITANT') and not deja_recommande
    
    form = RecommandationForm()
    
    context = {
        'prestataire': prestataire,
        'avis': avis,
        'peut_recommander': peut_recommander,
        'deja_recommande': deja_recommande,
        'form': form,
    }
    return render(request, 'annuaire/detail_prestataire.html', context)


@login_required
def ajouter_prestataire(request):
    if request.user.role != 'PRESTATAIRE':
        messages.error(request, "Accès refusé. Seuls les comptes prestataires peuvent créer une fiche.")
        return redirect('accueil')
        
    # Vérifier s'il a déjà une fiche
    if hasattr(request.user, 'prestataire_profile'):
        return redirect('modifier_prestataire', pk=request.user.prestataire_profile.pk)
        
    if request.method == 'POST':
        form = PrestataireForm(request.POST, request.FILES)
        if form.is_valid():
            prestataire = form.save(commit=False)
            prestataire.profil = request.user
            prestataire.save()
            messages.success(request, "Votre fiche a été créée avec succès ! Elle est en cours de modération par l'administration.")
            return redirect('accueil')
    else:
        form = PrestataireForm()
    return render(request, 'annuaire/ajouter_prestataire.html', {'form': form})


@login_required
def modifier_prestataire(request, pk):
    prestataire = get_object_or_404(Prestataire, pk=pk)
    
    # Vérification des permissions de modification
    if prestataire.profil != request.user:
        messages.error(request, "Action non autorisée. Ce profil ne vous appartient pas.")
        return redirect('accueil')
        
    if request.method == 'POST':
        form = PrestataireForm(request.POST, request.FILES, instance=prestataire)
        if form.is_valid():
            form.save()
            messages.success(request, "Votre fiche professionnelle a été mise à jour avec succès.")
            return redirect('detail_prestataire', pk=prestataire.pk)
    else:
        form = PrestataireForm(instance=prestataire)
    return render(request, 'annuaire/modifier_prestataire.html', {'form': form, 'prestataire': prestataire})


@login_required
def ajouter_recommandation(request, pk):
    prestataire = get_object_or_404(Prestataire, pk=pk)
    if request.user.role != 'HABITANT':
        messages.error(request, "Seuls les habitants peuvent émettre des recommandations.")
        return redirect('detail_prestataire', pk=pk)
        
    if Recommandation.objects.filter(prestataire=prestataire, auteur=request.user).exists():
        messages.warning(request, "Vous avez déjà rédigé une recommandation pour ce prestataire.")
        return redirect('detail_prestataire', pk=pk)
        
    if request.method == 'POST':
        form = RecommandationForm(request.POST)
        if form.is_valid():
            rec = form.save(commit=False)
            rec.prestataire = prestataire
            rec.auteur = request.user
            rec.save()
            messages.success(request, f"Merci ! Votre avis a été enregistré pour {prestataire.nom_professionnel}.")
        else:
            messages.error(request, "Erreur lors de l'enregistrement de votre recommandation.")
            
    return redirect('detail_prestataire', pk=pk)


# Vues pour le support natif de la Progressive Web App (PWA)

def manifest_view(request):
    manifest_data = {
        "name": "Carnet d'Adresses Douala",
        "short_name": "DoualaAdresses",
        "description": "Annuaire local de prestataires, réseau social et messagerie en temps réel pour Douala.",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0f172a",
        "theme_color": "#f59e0b",
        "orientation": "portrait-primary",
        "icons": [
            {
                "src": "/static/images/icon-192x192.png",
                "sizes": "192x192",
                "type": "image/png",
                "purpose": "any maskable"
            },
            {
                "src": "/static/images/icon-512x512.png",
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "any maskable"
            }
        ]
    }
    return HttpResponse(json.dumps(manifest_data), content_type="application/json")


def service_worker_view(request):
    # Charge le code JS du Service Worker et le retourne avec le Content-Type adéquat
    sw_code = """
const CACHE_NAME = 'douala-carnet-cache-v1';
const urlsToCache = [
  '/',
  '/recherche/',
  '/static/manifest.json',
  'https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.css',
  'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(urlsToCache))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.map(cacheName => {
          if (cacheName !== CACHE_NAME) {
            return caches.delete(cacheName);
          }
        })
      );
    }).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  // Ignorer les requêtes vers l'administration Django ou les WebSockets
  if (event.request.url.includes('/admin/') || event.request.url.startsWith('ws://') || event.request.url.startsWith('wss://')) {
    return;
  }
  
  event.respondWith(
    caches.match(event.request)
      .then(cachedResponse => {
        if (cachedResponse) {
          // Stale-While-Revalidate : renvoie la version en cache, met à jour en tâche de fond
          fetch(event.request).then(response => {
            if (response.status === 200) {
              caches.open(CACHE_NAME).then(cache => cache.put(event.request, response));
            }
          }).catch(() => {/* Ignorer silencieusement */});
          
          return cachedResponse;
        }

        return fetch(event.request)
          .then(response => {
            if (!response || response.status !== 200 || response.type !== 'basic') {
              return response;
            }
            const responseToCache = response.clone();
            caches.open(CACHE_NAME).then(cache => {
              cache.put(event.request, responseToCache);
            });
            return response;
          })
          .catch(() => {
            // Si la requête échoue (hors ligne) et concerne un template ou une fiche
            if (event.request.mode === 'navigate') {
              return caches.match('/');
            }
          });
      })
  );
});
"""
    return HttpResponse(sw_code, content_type="application/javascript")

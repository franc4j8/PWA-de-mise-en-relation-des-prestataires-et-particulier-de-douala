from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Publication, Commentaire

@login_required
def fil_actualite(request):
    if request.method == 'POST':
        contenu = request.POST.get('contenu')
        image = request.FILES.get('image')
        
        if contenu:
            Publication.objects.create(
                auteur=request.user,
                contenu=contenu,
                image=image
            )
            messages.success(request, "Votre publication a été partagée dans le fil de Douala !")
        else:
            messages.error(request, "Impossible de publier un message vide.")
        return redirect('fil_actualite')
        
    publications = Publication.objects.all().order_by('-date_creation')
    return render(request, 'annuaire/fil_actualite.html', {'publications': publications})


@login_required
def liker_publication(request, pk):
    publication = get_object_or_404(Publication, pk=pk)
    liked = False
    
    if publication.likes.filter(id=request.user.id).exists():
        publication.likes.remove(request.user)
    else:
        publication.likes.add(request.user)
        liked = True
        
    # Retourne du JSON pour une interaction AJAX fluide et moderne (sans recharger la page)
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': liked,
            'total_likes': publication.total_likes
        })
        
    return redirect('fil_actualite')


@login_required
def ajouter_commentaire(request, pk):
    publication = get_object_or_404(Publication, pk=pk)
    if request.method == 'POST':
        contenu = request.POST.get('contenu')
        if contenu:
            Commentaire.objects.create(
                publication=publication,
                auteur=request.user,
                contenu=contenu
            )
            messages.success(request, "Votre commentaire a été ajouté.")
        else:
            messages.error(request, "Impossible de publier un commentaire vide.")
            
    return redirect('fil_actualite')

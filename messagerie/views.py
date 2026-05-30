from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import Message

User = get_user_model()

@login_required
def messagerie(request):
    other_user_id = request.GET.get('avec_user')
    other_user = None
    messages_chat = []

    # Récupérer tous les profils (habitants et prestataires) pour lancer une discussion, hors soi-même
    tous_les_utilisateurs = User.objects.exclude(id=request.user.id).order_by('username')

    # Si un utilisateur spécifique est ciblé pour discuter
    if other_user_id:
        other_user = get_object_or_404(User, id=other_user_id)
        
        # Récupérer l'historique des messages bilatéraux
        messages_chat = Message.objects.filter(
            (Q(expediteur=request.user) & Q(destinataire=other_user)) |
            (Q(expediteur=other_user) & Q(destinataire=request.user))
        ).order_by('date_envoi')

        # Marquer comme lus les messages reçus de cet utilisateur spécifique
        Message.objects.filter(
            expediteur=other_user,
            destinataire=request.user,
            lu=False
        ).update(lu=True)

    # Récupérer les dernières personnes avec qui l'utilisateur a échangé des messages (discussions récentes)
    conversations = []
    messages_recents = Message.objects.filter(
        Q(expediteur=request.user) | Q(destinataire=request.user)
    ).order_by('-date_envoi')
    
    utilisateurs_vus = set()
    for msg in messages_recents:
        correspondant = msg.destinataire if msg.expediteur == request.user else msg.expediteur
        if correspondant.id not in utilisateurs_vus and correspondant.id != request.user.id:
            utilisateurs_vus.add(correspondant.id)
            
            # Nombre de messages non lus de ce correspondant
            non_lus_count = Message.objects.filter(
                expediteur=correspondant,
                destinataire=request.user,
                lu=False
            ).count()
            
            conversations.append({
                'utilisateur': correspondant,
                'dernier_message': msg,
                'non_lus': non_lus_count
            })

    context = {
        'tous_les_utilisateurs': tous_les_utilisateurs,
        'conversations': conversations,
        'other_user': other_user,
        'messages_chat': messages_chat,
    }
    return render(request, 'annuaire/messagerie.html', context)

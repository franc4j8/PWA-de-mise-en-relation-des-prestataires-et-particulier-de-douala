from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Profil, Prestataire, Recommandation, QUARTIERS_DOUALA

class InscriptionForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=Profil.ROLES, 
        widget=forms.Select(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all'})
    )
    quartier = forms.ChoiceField(
        choices=QUARTIERS_DOUALA, 
        
        widget=forms.Select(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all'})
    )
    telephone = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all', 'placeholder': 'Ex: +237 6xx xxx xxx'})
    )

    class Meta(UserCreationForm.Meta):
        model = Profil
        fields = UserCreationForm.Meta.fields + ('role', 'quartier', 'telephone')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field not in ['role', 'quartier', 'telephone']:
                self.fields[field].widget.attrs.update({'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all'})


class ConnexionForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all', 'placeholder': 'Nom d\'utilisateur'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all', 'placeholder': 'Mot de passe'})
    )


class PrestataireForm(forms.ModelForm):
    class Meta:
        model = Prestataire
        fields = ['nom_professionnel', 'metier', 'quartier', 'contact_telephone', 'description', 'photo1', 'photo2', 'photo3', 'photo4', 'photo5']
        widgets = {
            'nom_professionnel': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all', 'placeholder': 'Nom commercial de votre service'}),
            'metier': forms.Select(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all'}),
            'quartier': forms.Select(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all'}),
            'contact_telephone': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all', 'placeholder': 'Ex: 699 99 99 99'}),
            'description': forms.Textarea(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all', 'rows': 4, 'placeholder': 'Décrivez vos compétences, votre expérience et vos tarifs...'}),
            'photo1': forms.FileInput(attrs={'class': 'block w-full text-sm text-slate-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-amber-50 file:text-amber-700 hover:file:bg-amber-100'}),
            'photo2': forms.FileInput(attrs={'class': 'block w-full text-sm text-slate-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-amber-50 file:text-amber-700 hover:file:bg-amber-100'}),
            'photo3': forms.FileInput(attrs={'class': 'block w-full text-sm text-slate-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-amber-50 file:text-amber-700 hover:file:bg-amber-100'}),
            'photo4': forms.FileInput(attrs={'class': 'block w-full text-sm text-slate-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-amber-50 file:text-amber-700 hover:file:bg-amber-100'}),
            'photo5': forms.FileInput(attrs={'class': 'block w-full text-sm text-slate-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-amber-50 file:text-amber-700 hover:file:bg-amber-100'}),
        }


class RecommandationForm(forms.ModelForm):
    class Meta:
        model = Recommandation
        fields = ['note', 'commentaire']
        widgets = {
            'note': forms.Select(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all'}),
            'commentaire': forms.Textarea(attrs={'class': 'w-full px-4 py-3 rounded-lg border border-slate-300 focus:outline-none focus:ring-2 focus:ring-amber-500 transition-all', 'rows': 3, 'placeholder': 'Partagez votre avis sur la qualité du service, le respect des délais...'}),
        }

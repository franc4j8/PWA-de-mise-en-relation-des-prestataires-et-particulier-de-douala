from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Profil, Prestataire, Recommandation

class ProfilAdmin(UserAdmin):
    model = Profil
    list_display = ['username', 'email', 'role', 'quartier', 'telephone', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Informations Douala', {'fields': ('role', 'quartier', 'telephone', 'photo_profil')}),
    )

class PrestataireAdmin(admin.ModelAdmin):
    list_display = ['nom_professionnel', 'metier', 'quartier', 'contact_telephone', 'is_valide', 'note_moyenne', 'date_creation']
    list_filter = ['is_valide', 'metier', 'quartier']
    search_fields = ['nom_professionnel', 'description']
    actions = ['valider_prestataires', 'suspendre_prestataires']

    def valider_prestataires(self, request, queryset):
        rows_updated = queryset.update(is_valide=True)
        self.message_user(request, f"{rows_updated} prestataires ont été validés et publiés dans l'annuaire.")
    valider_prestataires.short_description = "Valider et publier les fiches sélectionnées"

    def suspendre_prestataires(self, request, queryset):
        rows_updated = queryset.update(is_valide=False)
        self.message_user(request, f"{rows_updated} prestataires ont été suspendus temporairement.")
    suspendre_prestataires.short_description = "Suspendre temporairement les fiches"

class RecommandationAdmin(admin.ModelAdmin):
    list_display = ['prestataire', 'auteur', 'note', 'date_creation']
    list_filter = ['note', 'date_creation']
    search_fields = ['commentaire']

admin.site.register(Profil, ProfilAdmin)
admin.site.register(Prestataire, PrestataireAdmin)
admin.site.register(Recommandation, RecommandationAdmin)

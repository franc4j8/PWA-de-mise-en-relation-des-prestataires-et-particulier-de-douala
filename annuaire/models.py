from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import Avg

QUARTIERS_DOUALA = [

    # ARRONDISSEMENT DOUALA 1
    ('Akwa', 'Akwa'),
    ('Bali', 'Bali'),
    ('Bonanjo', 'Bonanjo'),
    ('Bonapriso', 'Bonapriso'),
    ('Deido', 'Deido'),
    ('New Bell', 'New Bell'),

    # ARRONDISSEMENT DOUALA 2
    ('Bepanda', 'Bépanda'),
    ('Ndogbong', 'Ndogbong'),
    ('Cite-Sic', 'Cité SIC'),
    ('Makepe', 'Makepe'),
    ('Kotto', 'Kotto'),
    ('Logpom', 'Logpom'),
    ('PK8', 'PK8'),
    ('PK9', 'PK9'),
    ('PK10', 'PK10'),
    ('PK11', 'PK11'),
    ('PK12', 'PK12'),
    ('Village', 'Village'),
    ('Bonamoussadi', 'Bonamoussadi'),
    ('Denver', 'Denver'),
    ('Yonyong', 'Yonyong'),
    ('Santa Barbara', 'Santa Barbara'),
    ('Ndogpassi', 'Ndogpassi'),
    ('Ndogsimbi', 'Ndogsimbi'),

    # ARRONDISSEMENT DOUALA 3
    ('Logbaba', 'Logbaba'),
    ('Ndokoti', 'Ndokoti'),
    ('Oyack', 'Oyack'),
    ('Bilongue', 'Bilongue'),
    ('Nylon', 'Nylon'),
    ('Brazzaville', 'Brazzaville'),
    ('Ndogpassi-1', 'Ndogpassi 1'),
    ('Ndogpassi-2', 'Ndogpassi 2'),
    ('Ndogpassi-3', 'Ndogpassi 3'),
    ('Yassa', 'Yassa'),

    # ARRONDISSEMENT DOUALA 4
    ('Bonaberi', 'Bonabéri'),
    ('Bonassama', 'Bonassama'),
    ('Mabanda', 'Mabanda'),
    ('Mabanda-Missoke', 'Mabanda Missoké'),
    ('Bojongo', 'Bojongo'),
    ('Mambanda', 'Mambanda'),
    ('Grand-Hangar', 'Grand Hangar'),
    ('Bonendale', 'Bonendalè'),
    ('Sodiko', 'Sodiko'),

    # ARRONDISSEMENT DOUALA 5
    ('Makepe-Missoke', 'Makepe Missoké'),
    ('Bangue', 'Bangue'),
    ('Kotto-Village', 'Kotto Village'),
    ('Lendi', 'Lendi'),
    ('Logbessou', 'Logbessou'),
    ('Mobimbia', 'Mobimbia'),
    ('Mbangue', 'Mbangue'),
    ('Ndoghem', 'Ndoghem'),
    ('PK14', 'PK14'),
    ('PK15', 'PK15'),
    ('PK16', 'PK16'),

    # AUTRES QUARTIERS CONNUS
    ('Japoma', 'Japoma'),
    ('Cite-des-Palmiers', 'Cité des Palmiers'),
    ('Beedi', 'Beedi'),
    ('Mboppi', 'Mboppi'),
    ('Bassa', 'Bassa'),
    ('Bonadikombo', 'Bonadikombo'),
    ('Bonamoussadi-Village', 'Bonamoussadi Village'),
    ('Ange-Raphael', 'Ange Raphaël'),
    ('Ancien-3eme', 'Ancien 3ème'),
    ('Petit-Wouri', 'Petit Wouri'),
    ('Village-Ngodi', 'Village Ngodi'),
    ('Nkololoun', 'Nkololoun'),
    ('Bonamatoumbe', 'Bonamatoumbé'),
    ('Bonendale-Plateau', 'Bonendalè Plateau'),
    ('Bwang-Bakoko', 'Bwang Bakoko'),
]

METIERS = [

    # BTP & CONSTRUCTION
    ('Macon', 'Maçon (Construction & Rénovation)'),
    ('Plombier', 'Plombier (Plomberie & Tuyauterie)'),
    ('Electricien', 'Électricien (Bâtiment & Industriel)'),
    ('Menuisier-Bois', 'Menuisier Bois'),
    ('Menuisier-Aluminium', 'Menuisier Aluminium'),
    ('Carreleur', 'Carreleur'),
    ('Peintre-Batiment', 'Peintre Bâtiment'),
    ('Soudeur', 'Soudeur Métallique'),
    ('Ferrailleur', 'Ferrailleur'),
    ('Vitrier', 'Vitrier'),
    ('Architecte', 'Architecte'),
    ('Dessinateur-BTP', 'Dessinateur BTP'),
    ('Conducteur-Travaux', 'Conducteur de Travaux'),
    ('Geometre', 'Géomètre'),
    ('Ingenieur-BTP', 'Ingénieur BTP'),

    # AUTOMOBILE & TRANSPORT
    ('Mecanicien-Auto', 'Mécanicien Automobile'),
    ('Mecanicien-Moto', 'Mécanicien Moto'),
    ('Electricien-Auto', 'Électricien Automobile'),
    ('Tolerie-Peinture', 'Tôlerie & Peinture Auto'),
    ('Vulcanisateur', 'Vulcanisateur'),
    ('Chauffeur', 'Chauffeur'),
    ('Chauffeur-Livreur', 'Chauffeur Livreur'),
    ('Conducteur-Moto', 'Conducteur Moto-Taxi'),

    # FROID & ELECTRONIQUE
    ('Froid-Climatisation', 'Technicien Froid & Climatisation'),
    ('Reparateur-TV', 'Réparateur TV'),
    ('Reparateur-Telephone', 'Réparateur Téléphones'),
    ('Reparateur-Electromenager', 'Réparateur Électroménager'),
    ('Installateur-Solaire', 'Installateur Solaire'),
    ('Technicien-Reseau', 'Technicien Réseau'),
    ('Informaticien', 'Informaticien / Développeur'),
    ('Community-Manager', 'Community Manager'),
    ('Infographiste', 'Infographiste / Designer'),
    ('Monteur-Video', 'Monteur Vidéo'),
    ('Photographe', 'Photographe'),
    ('Videaste', 'Vidéaste'),

    # MODE & BEAUTE
    ('Coiffeur', 'Coiffeur'),
    ('Coiffeuse', 'Coiffeuse'),
    ('Barbier', 'Barbier'),
    ('Couturier', 'Couturier'),
    ('Styliste', 'Styliste'),
    ('Maquilleuse', 'Maquilleuse'),
    ('Estheticienne', 'Esthéticienne'),
    ('Prothesiste-Ongulaire', 'Prothésiste Ongulaire'),

    # RESTAURATION & EVENEMENTIEL
    ('Traiteur', 'Traiteur'),
    ('Cuisinier', 'Cuisinier'),
    ('Patisserie', 'Pâtisserie'),
    ('Serveur', 'Serveur / Serveuse'),
    ('Decorateur', 'Décorateur Événementiel'),
    ('DJ', 'DJ / Animateur'),
    ('Sonorisateur', 'Sonorisateur'),
    ('Organisateur-Evenement', 'Organisateur Événementiel'),

    # ARTISANAT
    ('Cordonnier', 'Cordonnier'),
    ('Tapissier', 'Tapissier'),
    ('Bijoutier', 'Bijoutier'),
    ('Serrurier', 'Serrurier'),
    ('Graveur', 'Graveur'),
    ('Imprimeur', 'Imprimeur'),

    # SERVICES DOMESTIQUES
    ('Menagere', 'Ménagère'),
    ('Baby-Sitter', 'Baby-sitter'),
    ('Gardien', 'Gardien'),
    ('Agent-Entretien', 'Agent d’Entretien'),
    ('Jardinier', 'Jardinier'),
    ('Laveur-Auto', 'Laveur Auto'),

    # SANTE & BIEN-ETRE
    ('Infirmier', 'Infirmier'),
    ('Aide-Soignant', 'Aide-soignant'),
    ('Kinesitherapeute', 'Kinésithérapeute'),
    ('Coach-Sportif', 'Coach Sportif'),

    # COMMERCE & BUSINESS
    ('Commercial', 'Commercial'),
    ('Marketeur', 'Marketeur'),
    ('Gestionnaire', 'Gestionnaire'),
    ('Comptable', 'Comptable'),
    ('Consultant', 'Consultant'),

    # EDUCATION & FORMATION
    ('Enseignant', 'Enseignant'),
    ('Formateur', 'Formateur'),
    ('Traducteur', 'Traducteur'),

    # NUMERIQUE & IA
    ('Developpeur-Web', 'Développeur Web'),
    ('Developpeur-Mobile', 'Développeur Mobile'),
    ('Data-Analyst', 'Data Analyst'),
    ('Cybersecurite', 'Expert Cybersécurité'),
    ('IA-Engineer', 'Ingénieur Intelligence Artificielle'),
]

class Profil(AbstractUser):
    ROLES = [
        ('HABITANT', 'Habitant (Utilisateur standard)'),
        ('PRESTATAIRE', 'Prestataire de service'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLES, default='HABITANT')
    quartier = models.CharField(max_length=50, choices=QUARTIERS_DOUALA, default='Akwa')
    telephone = models.CharField(max_length=15, blank=True, null=True)
    photo_profil = models.ImageField(upload_to='profils/', blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class Prestataire(models.Model):
    profil = models.OneToOneField(Profil, on_delete=models.CASCADE, related_name='prestataire_profile')
    nom_professionnel = models.CharField(max_length=100)
    metier = models.CharField(max_length=50, choices=METIERS)
    quartier = models.CharField(max_length=50, choices=QUARTIERS_DOUALA)
    contact_telephone = models.CharField(max_length=20)
    description = models.TextField()
    photo1 = models.ImageField(upload_to='prestataires/', blank=True, null=True)
    photo2 = models.ImageField(upload_to='prestataires/', blank=True, null=True)
    photo3 = models.ImageField(upload_to='prestataires/', blank=True, null=True)
    photo4 = models.ImageField(upload_to='prestataires/', blank=True, null=True)
    photo5 = models.ImageField(upload_to='prestataires/', blank=True, null=True)
    is_valide = models.BooleanField(default=False, verbose_name="Validé par l'administration")
    date_creation = models.DateTimeField(auto_now_add=True)

    @property
    def note_moyenne(self):
        avg = self.recommandations.aggregate(Avg('note'))['note__avg']
        return round(avg, 1) if avg else 0.0

    @property
    def total_recommandations(self):
        return self.recommandations.count()

    def __str__(self):
        return f"{self.nom_professionnel} - {self.get_metier_display()} ({self.quartier})"


class Recommandation(models.Model):
    prestataire = models.ForeignKey(Prestataire, on_delete=models.CASCADE, related_name='recommandations')
    auteur = models.ForeignKey(Profil, on_delete=models.CASCADE, related_name='avis_laisses')
    note = models.IntegerField(choices=[(i, f"{i} Étoiles") for i in range(1, 6)])
    commentaire = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_creation']
        unique_together = ('prestataire', 'auteur')  # Un habitant ne peut laisser qu'un seul avis par prestataire

    def __str__(self):
        return f"Avis de {self.auteur.username} pour {self.prestataire.nom_professionnel} ({self.note}/5)"

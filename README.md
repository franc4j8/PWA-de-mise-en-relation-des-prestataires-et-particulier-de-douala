# Carnet d'Adresses Douala (Progressive Web App - PWA)

Ce projet est une solution logicielle innovante conçue en tant que Progressive Web App (PWA). Elle intègre un **annuaire local de prestataires/artisans** pour la ville de Douala, un **réseau social urbain** de proximité (partage d'actualités, likes, commentaires) et un système de **messagerie privée bilatérale en temps réel** via WebSockets (Django Channels).

---

## 🚀 Stack Technologique
- **Backend** : Django 5.x (Python 3.11+)
- **Base de Données** : SQLite (idéal pour le développement et la validation)
- **Frontend** : HTML5 sémantique, Tailwind CSS (via CDN) et JavaScript natif
- **Temps Réel** : Django Channels avec un gestionnaire de canaux en mémoire (`InMemoryChannelLayer`) pour une installation instantanée en local
- **PWA (Progressive Web App)** : Manifest JSON, Service Worker natif (mise en cache strategically et support hors ligne complet)

---

## 🛠️ Instructions d'Installation et d'Exécution

Suivez ces étapes simples pour démarrer l'application sur votre machine locale.

### 1. Cloner ou extraire le projet
Assurez-vous d'être dans le répertoire racine du projet `carnet-adresses-douala/`.

### 2. Créer et activer l'environnement virtuel (venv)
- **Sur Windows :**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
- **Sur Linux / macOS :**
  ```bash
  python -m venv venv
  source venv/bin/activate
  ```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Lancer les migrations de base de données
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Créer un compte administrateur (Superutilisateur)
```bash
python manage.py createsuperuser
```
*(Saisissez un nom d'utilisateur, un email et un mot de passe de votre choix pour vous connecter au back-office d'administration)*

### 6. Lancer le serveur de développement (Daphne/ASGI)
```bash
python manage.py runserver
```

L'application est désormais accessible à l'adresse suivante : **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## ⚙️ Administration & Modération
1. Connectez-vous à la console d'administration sur **[http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)** avec vos identifiants superutilisateur.
2. Vous pouvez modérer les inscriptions de prestataires et valider leurs fiches. Par défaut, pour être affichée dans l'annuaire public, une fiche prestataire doit être marquée comme **Validée** (`is_valide = True`) par l'administrateur dans le back-office.
3. Des actions groupées de validation et de suspension rapide sont disponibles pour faciliter le travail de modération.

---

## 📴 Fonctionnalités PWA
- **Installabilité** : Sur Chrome (Desktop ou Mobile) ou Safari (iOS), cliquez sur le bouton "Ajouter à l'écran d'accueil" pour installer l'application comme une application native.
- **Mode Hors Ligne** : Le Service Worker met automatiquement en cache les feuilles de style globales, les polices de caractères, et les fiches prestataires consultées, permettant de les relire même sans connexion Internet.

# Valorant Data Explorer 🎮

Une application web légère et performante pour parcourir, rechercher et visualiser les données compétitives de Valorant. Ce projet transforme des jeux de données JSON bruts (issus de l'API PandaScore) en une base de données SQL structurée et propose une interface Flask conviviale.

## 🚀 Fonctionnalités

-   **Ingestion de données automatisée** : Scripts Python personnalisés pour nettoyer et migrer plusieurs fichiers JSON vers une base de données SQLite unifiée.
-   **Interface Riche** : Tableau de bord clair et responsive construit avec **Bootstrap 5**.
-   **Intégration d'images** : Lie automatiquement les portraits des Agents, les visuels des Maps et les logos des Équipes à partir des données brutes.
-   **Recherche Intelligente** : Barre de recherche dynamique alimentée par SQL pour filtrer des milliers d'entrées (Joueurs, Équipes, Matchs, etc.).
-   **Navigation Optimisée** : Pagination côté serveur (20 éléments par page) pour une navigation fluide.

## 🛠️ Stack Technique

-   **Backend** : Python 3, Flask
-   **Base de données** : SQLite3
-   **Frontend** : HTML5, Jinja2, Bootstrap 5
-   **Données** : JSON (structure API PandaScore)

## 📁 Structure du Projet

```text
├── app.py              # Application Flask principale
├── create_db.py        # Script d'initialisation de la BDD et mapping des images
├── data/
│   ├── raw/            # Fichiers JSON originaux (contenant les URLs d'images)
│   └── clean/          # Fichiers JSON nettoyés et pré-traités
├── templates/
│   ├── layout.html     # Template de base avec navigation
│   └── list.html       # Tableau de données générique avec recherche & pagination
└── valorant.db         # Base de données SQLite générée
```

## ⚙️ Installation & Configuration

1. **Cloner le dépôt**
   ```bash
   git clone https://github.com/votre-nom-utilisateur/valorant-data-explorer.git
   cd valorant-data-explorer
   ```

2. **Installer les dépendances**
   ```bash
   pip install flask
   ```

3. **Initialiser la base de données**
   (Cela traitera les fichiers JSON et créera `valorant.db`)
   ```bash
   python3 create_db.py
   ```

4. **Lancer l'application**
   ```bash
   python3 app.py
   ```

5. **Ouvrir dans votre navigateur**
   Accédez à l'interface sur [http://127.0.0.1:5001](http://127.0.0.1:5001)

## 📊 Catégories de Données Disponibles

-   **Agents** : Voir tous les agents avec leurs portraits.
-   **Maps** : Galerie visuelle des cartes compétitives.
-   **Teams** : Parcourir les équipes professionnelles et leurs logos.
-   **Players** : Rechercher dans une base de plus de 7 000 joueurs professionnels.
-   **Matches & Series** : Suivre l'historique des tournois et les résultats.
-   **Tournaments** : Liste des événements compétitifs.

## 📝 Licence

Ce projet a été développé dans le cadre d'un cours de Data Mining / API. Données fournies par PandaScore.
